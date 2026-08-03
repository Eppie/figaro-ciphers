// crack_25.cpp — exploratory key recovery for the 1894 "25" family.
//
// Hypotheses tested (all word-local, as required by the cross-ad repeats
// "vrxv dlgq", "x'cloh", "ecluhtv" at incompatible stream offsets):
//   MONO       one substitution alphabet
//   ALT2SPLIT  two alphabets alternating by 1-based position in word;
//              an elision letter (before ') is its own one-letter word
//   ALT2JOIN   as above, but "x'cloh" runs on as one six-letter word
//   ALT3SPLIT/ALT3JOIN  three cycling alphabets
//
// Scoring: French quadgram log10 probabilities (space-padded) built from a
// plain-text corpus, plus a dictionary bonus for whole decoded words found in
// the corpus lexicon. Search: simulated annealing, parallel restarts on all
// hardware threads.
//
// Outcome (retained for the record): repeat-offset analysis first ruled out
// every periodic key ("isozr" recurs at offsets 6 and 7; "yap" at three
// different residues), leaving a monoalphabetic layer. MONO annealing on the
// 140 solid letters converged to a near-key with "depart", "ecrirai" and
// "cherie" visible; polishing it against the cross-ad repeats ("idolos",
// "kyl...yap", "zfop") produced the exact key, which turned out to be a
// class-preserving double Caesar: vowels +2 along a e i o u y, consonants -2
// along b c d f g h j k l m n p q r s t v x z. solve_xum.py states it
// deterministically; every one of the 140 letters re-enciphers exactly save
// one printed g for y (avecto(g)i).
// Build:  clang++ -O3 -std=c++17 -pthread -o crack_25 crack_25.cpp
// Run:    ./crack_25 <french-corpus.txt> [MONO|ALT2SPLIT|ALT2JOIN|...]
// e.g.    ./crack_25 ../../research/sources/corpora/monte-cristo-t1/pg17989.txt
//
// Outcome (retained for the record): MONO converges to noise; ALT2SPLIT
// converges in seconds to French ("sous/tous quel/bien", "es tu", "t'aime",
// "enfants") and its two recovered tables are, on their constrained cells,
// the +2 and +3 Caesar rows of the 25-letter no-w alphabet. Hand analysis of
// the per-word phase then showed the alternation does not restart per word at
// all: the 2,3 key runs continuously over each whole message. The final
// deterministic statement of the system is solve_25.py; the residual-word
// audit is crack_25_lexicon.py.
#include <algorithm>
#include <array>
#include <cmath>
#include <cstdint>
#include <cstdio>
#include <cstring>
#include <fstream>
#include <mutex>
#include <random>
#include <string>
#include <thread>
#include <unordered_map>
#include <vector>

static const char *ADS[][2] = {
    {"18940207-XUM", "gomipq isozryu kylbyatrpoqyp"},
    {"18940224-XUM", "gosuqisozrgu kylzfopik yap"},
    {"18950729-XUM", "naeirujkylikyap"},
    {"18950730-XUM", "idolosokizfopuojo"},
    {"18950813-Xum", "orbuqryar idolos"},
    {"18950910-Xum", "ozpupiumip gyaplijbaqikobu"},
    {"18960229-XUM", "jisopuro golosuqmiq"},
};
static const int NADS = 7;

// ---------- corpus ----------
// Minimal UTF-8 reader that folds French accented letters to their base
// letter and keeps only [a-z] and word breaks.
static std::string load_corpus(const char *path) {
  std::ifstream f(path, std::ios::binary);
  if (!f) { std::fprintf(stderr, "cannot open %s\n", path); std::exit(1); }
  std::string raw((std::istreambuf_iterator<char>(f)),
                  std::istreambuf_iterator<char>());
  std::string out;
  out.reserve(raw.size());
  bool inword = false;
  auto emit = [&](char c) { out.push_back(c); inword = true; };
  auto brk = [&]() {
    if (inword) out.push_back(' ');
    inword = false;
  };
  for (size_t i = 0; i < raw.size(); ++i) {
    unsigned char c = raw[i];
    if (c < 0x80) {
      if (c >= 'a' && c <= 'z') emit((char)c);
      else if (c >= 'A' && c <= 'Z') emit((char)(c - 'A' + 'a'));
      else brk();
      continue;
    }
    if ((c == 0xC3 || c == 0xC5) && i + 1 < raw.size()) {
      unsigned char d = raw[++i];
      unsigned cp = ((c & 0x1F) << 6) | (d & 0x3F);
      const char *m = nullptr;
      switch (cp) {
        case 0xE0: case 0xE1: case 0xE2: case 0xE4: m = "a"; break;
        case 0xE7: m = "c"; break;
        case 0xE8: case 0xE9: case 0xEA: case 0xEB: m = "e"; break;
        case 0xEC: case 0xED: case 0xEE: case 0xEF: m = "i"; break;
        case 0xF2: case 0xF3: case 0xF4: case 0xF6: m = "o"; break;
        case 0xF9: case 0xFA: case 0xFB: case 0xFC: m = "u"; break;
        case 0xC0: case 0xC1: case 0xC2: case 0xC4: m = "a"; break;
        case 0xC7: m = "c"; break;
        case 0xC8: case 0xC9: case 0xCA: case 0xCB: m = "e"; break;
        case 0xCC: case 0xCD: case 0xCE: case 0xCF: m = "i"; break;
        case 0xD2: case 0xD3: case 0xD4: case 0xD6: m = "o"; break;
        case 0xD9: case 0xDA: case 0xDB: case 0xDC: m = "u"; break;
        case 0x153: case 0x152: m = "oe"; break;  // œ Œ
        default: break;
      }
      if (m) { while (*m) emit(*m++); } else brk();
      continue;
    }
    // other multi-byte sequences: skip continuation bytes, break word
    brk();
  }
  return out;
}

// ---------- model ----------
struct Model {
  std::unordered_map<uint32_t, float> quad;  // packed 4x5-bit key
  float floor_;
  std::unordered_map<std::string, float> lex;  // word -> log10 count bonus
};

static inline uint32_t pack(const char *s) {
  auto v = [](char c) -> uint32_t { return c == ' ' ? 26u : (uint32_t)(c - 'a'); };
  return v(s[0]) | (v(s[1]) << 5) | (v(s[2]) << 10) | (v(s[3]) << 15);
}

static Model build_model(const std::string &corpus) {
  Model m;
  std::string seq = " " + corpus + " ";
  std::unordered_map<uint32_t, uint32_t> counts;
  for (size_t i = 0; i + 3 < seq.size(); ++i)
    counts[pack(seq.c_str() + i)]++;
  double total = 0;
  for (auto &kv : counts) total += kv.second;
  m.floor_ = (float)std::log10(0.01 / total);
  for (auto &kv : counts)
    m.quad[kv.first] = (float)std::log10(kv.second / total);
  std::unordered_map<std::string, uint32_t> wc;
  size_t p = 0;
  while (p < corpus.size()) {
    size_t q = corpus.find(' ', p);
    if (q == std::string::npos) q = corpus.size();
    if (q > p) wc[corpus.substr(p, q - p)]++;
    p = q + 1;
  }
  for (auto &kv : wc)
    if (kv.second >= 2) m.lex[kv.first] = (float)(1.0 + std::log10(kv.second));
  return m;
}

// ---------- ciphertext ----------
struct Word {
  std::string ct;      // cipher letters
  int phase0;          // starting phase (for JOIN continuation after ')
};

static std::vector<Word> make_words(bool split) {
  std::vector<Word> ws;
  for (int a = 0; a < NADS; ++a) {
    const char *s = ADS[a][1];
    std::string w;
    int phase = 0;
    for (const char *p = s;; ++p) {
      char c = *p;
      if (c >= 'a' && c <= 'z') { w.push_back(c); continue; }
      if (c == '\'') {
        if (split) {
          if (!w.empty()) ws.push_back({w, 0});
          w.clear();
        }
        continue;  // join: keep accumulating, phase runs on
      }
      if (!w.empty()) { ws.push_back({w, phase}); w.clear(); }
      if (!c) break;
    }
  }
  return ws;
}

// ---------- scoring ----------
struct Problem {
  std::vector<Word> words;
  int ntab;
  const Model *model;
  double word_bonus_scale = 2.0;
};

static double score_key(const Problem &pr, const std::array<std::string, 3> &tabs) {
  std::string seq;
  seq.reserve(280);
  seq.push_back(' ');
  double bonus = 0;
  std::string dec;
  for (auto &w : pr.words) {
    dec.clear();
    for (size_t i = 0; i < w.ct.size(); ++i) {
      const std::string &t = tabs[((int)i) % pr.ntab];
      dec.push_back(t[w.ct[i] - 'a']);
    }
    auto it = pr.model->lex.find(dec);
    if (it != pr.model->lex.end())
      bonus += pr.word_bonus_scale * it->second * (double)dec.size();
    seq += dec;
    seq.push_back(' ');
  }
  double s = 0;
  for (size_t i = 0; i + 3 < seq.size(); ++i) {
    auto it = pr.model->quad.find(pack(seq.c_str() + i));
    s += (it == pr.model->quad.end()) ? pr.model->floor_ : it->second;
  }
  return s + bonus;
}

// ---------- annealing ----------
struct Result {
  double score = -1e18;
  std::array<std::string, 3> tabs;
};

static void anneal_thread(const Problem &pr, int seed, int restarts, Result *out,
                          std::mutex *mtx) {
  std::mt19937 rng(seed);
  std::uniform_real_distribution<double> U(0.0, 1.0);
  static const char *AL = "abcdefghijklmnopqrstuvwxyz";
  for (int r = 0; r < restarts; ++r) {
    std::array<std::string, 3> tabs;
    for (int t = 0; t < pr.ntab; ++t) {
      tabs[t] = AL;
      std::shuffle(tabs[t].begin(), tabs[t].end(), rng);
    }
    double cur = score_key(pr, tabs);
    std::array<std::string, 3> best = tabs;
    double bestsc = cur;
    for (double T = 8.0; T > 0.05; T *= 0.97) {
      for (int k = 0; k < 900; ++k) {
        int t = (int)(rng() % pr.ntab);
        int i = (int)(rng() % 26), j = (int)(rng() % 26);
        if (i == j) continue;
        std::swap(tabs[t][i], tabs[t][j]);
        double s2 = score_key(pr, tabs);
        if (s2 >= cur || U(rng) < std::exp((s2 - cur) / T)) {
          cur = s2;
          if (cur > bestsc) { bestsc = cur; best = tabs; }
        } else {
          std::swap(tabs[t][i], tabs[t][j]);
        }
      }
    }
    std::lock_guard<std::mutex> g(*mtx);
    if (bestsc > out->score) { out->score = bestsc; out->tabs = best; }
  }
}

static void show(const Problem &pr, const Result &res, bool split) {
  for (int a = 0; a < NADS; ++a) {
    const char *s = ADS[a][1];
    std::string line;
    int i = 0;  // phase within current word
    for (const char *p = s; *p; ++p) {
      char c = *p;
      if (c >= 'a' && c <= 'z') {
        line.push_back(res.tabs[i % pr.ntab][c - 'a']);
        ++i;
      } else if (c == '\'') {
        line.push_back('\'');
        if (split) i = 0;
      } else {
        line.push_back(c);
        i = 0;
      }
    }
    std::printf("  %s: %s\n", ADS[a][0], line.c_str());
  }
  for (int t = 0; t < pr.ntab; ++t)
    std::printf("  tab%d: abcdefghijklmnopqrstuvwxyz -> %s\n", t + 1,
                res.tabs[t].c_str());
}

int main(int argc, char **argv) {
  if (argc < 2) { std::fprintf(stderr, "usage: crack_25 corpus.txt [HYP...]\n"); return 1; }
  std::string corpus = load_corpus(argv[1]);
  Model model = build_model(corpus);
  std::fprintf(stderr, "corpus letters+breaks: %zu, lexicon: %zu, quadgrams: %zu\n",
               corpus.size(), model.lex.size(), model.quad.size());
  std::vector<std::string> hyps;
  for (int i = 2; i < argc; ++i) hyps.push_back(argv[i]);
  if (hyps.empty()) hyps = {"MONO", "ALT2SPLIT", "ALT2JOIN", "ALT3SPLIT", "ALT3JOIN"};
  unsigned nthreads = std::max(2u, std::thread::hardware_concurrency());
  for (auto &h : hyps) {
    bool split = h.find("SPLIT") != std::string::npos;
    int ntab = h.rfind("ALT2", 0) == 0 ? 2 : h.rfind("ALT3", 0) == 0 ? 3 : 1;
    Problem pr{make_words(ntab == 1 || split), ntab, &model};
    Result res;
    std::mutex mtx;
    std::vector<std::thread> ths;
    int restarts_per_thread = 12;
    for (unsigned t = 0; t < nthreads; ++t)
      ths.emplace_back(anneal_thread, std::cref(pr), 1000 + 77 * t + (int)h.size(),
                       restarts_per_thread, &res, &mtx);
    for (auto &t : ths) t.join();
    int nletters = 0;
    for (auto &w : pr.words) nletters += (int)w.ct.size();
    std::printf("%s: best %.1f (%d letters, %u threads x %d restarts)\n", h.c_str(),
                res.score, nletters, nthreads, restarts_per_thread);
    show(pr, res, split);
    std::printf("\n");
  }
  return 0;
}
