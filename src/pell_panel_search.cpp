// Ordered triple correlations using reflection of the whole word.
// Compile with c++ -O3 -std=c++17. Depth 2..23 (T through 22), D<n<=INT_MAX prime or n=0.
#include "pell_counts.hpp"
#include <iostream>
#include <random>
#include <set>
using namespace std;
using pell::Col;
using pell::Counts;
using pell::Pair;

// Generate a bounded menu. Retain the columns with few near ties.
// A returned witness is always checked independently by Python.
struct Entry {
  int score, a, b;
  Col x;
};
void search(Counts &m, int seed, int trials, int cap, bool even) {
  mt19937 rng(seed);
  int bound = (m.n ? m.n / 2 : m.width[m.d][m.top] / 3) - 1;
  vector<Entry> bank;
  vector<Pair> ties;
  int size = even ? m.N / 2 : m.N;
  int best = 2147483647;
  for (int t = 0; t < trials; t++) {
    int a = 1 + rng() % bound, b = 1 + rng() % bound;
    if (a > b)
      swap(a, b);
    if (t % 25 == 0)
      cerr << "depth " << m.d << " sample " << t << " best " << best << endl;
    auto x = m.column(a, b);
    if (even) {
      for (int i = 0; i < size; i++)
        x[i] = x[2 * i];
      x.resize(size);
    }
    auto [mn, mx] = minmax_element(x.begin(), x.end());
    if (*mx - *mn < m.N / 3 || *mx - *mn > 40 * m.N)
      continue;
    Col head(*mx - *mn + 1, -1), prev(m.N);
    ties.clear();
    int score = 0;
    for (int i = 0; i < size && score < 100 * m.N; i++) {
      int &r = head[x[i] - *mn];
      for (int j = r; j >= 0 && score < 100 * m.N; j = prev[j]) {
        int diff = i ^ j;
        score += 1 + 5 * (diff < 1024) + 20 * (diff < 64);
        ties.emplace_back(i, j);
      }
      prev[i] = r;
      r = i;
    }
    if (score >= 100 * m.N)
      continue;
    // Early reject on pairs whose low-order bits differ.
    auto mid = partition(ties.begin(), ties.end(),
                         [](auto ij) { return (ij.first ^ ij.second) < 1024; });
    partition(ties.begin(), mid,
              [](auto ij) { return (ij.first ^ ij.second) < 64; });
    for (const auto &e : bank) {
      int bad = 0;
      for (auto [i, j] : ties)
        if (e.x[i] == e.x[j] && ++bad >= best)
          break;
      if (bad < best) {
        best = bad;
        cout << m.d << " " << m.n << " " << t << " " << bad << " " << a << " "
             << b << " " << e.a << " " << e.b << endl;
        if (!best)
          return;
      }
    }
    if (int(bank.size()) < cap || score < bank.back().score) {
      x.shrink_to_fit();
      bank.push_back({score, a, b, std::move(x)});
      sort(bank.begin(), bank.end(),
           [](const auto &l, const auto &r) { return l.score < r.score; });
      if (int(bank.size()) > cap)
        bank.pop_back();
    }
  }
}
// Search around low-cost columns and keep a fraction of uniform proposals.
// The two initial S20 columns reproduce the previous one-tie baseline.
struct Cand {
  double cost;
  int a, b;
  Col x;
};
void optimize(int seed, int limit, int cap, int depth, int prime, bool local = false) {
  Counts m(depth, prime, 0);
  mt19937 rng(seed);
  vector<Cand> bank;
  vector<Pair> ties;
  int buckets = depth == 23 ? 1 << 23 : 1 << 21;
  Col prev(m.N), head(buckets);
  set<Pair> used;
  int best = 1000;
  const int tick = 100;
  for (int t = 0; t < limit; t++) {
    int a, b;
    // Small perturbations of low-cost or near-complete S23 columns.
    constexpr Pair centers[] = {
        {622542335, 714505535}, {616154434, 798381285},
        {607207098, 799882551}, {605721072, 800192235},
        {615920602, 798380878}, {607208859, 799881399},
        {685350205, 806991604}, {616791834, 795208978}};
    if (local && t < 8) {
      a = centers[t].first;
      b = centers[t].second;
    } else if (t == 0 && depth == 20) {
      a = 63230749;
      b = 63841130;
    } else if (t == 1 && depth == 20) {
      a = 23813754;
      b = 25524690;
    } else if (bank.empty() || (!local && (t < 100 || rng() % 5 == 0))) {
      int base = depth == 23 ? int(int64_t(m.n) * 27 / 100) : m.n / 5;
      int span = depth == 23 ? int(int64_t(m.n) * 12 / 100) : m.n / 5;
      a = base + rng() % span;
      b = base + rng() % span;
    } else {
      int k = rng() % min(int(bank.size()), 60);
      a = bank[k].a;
      b = bank[k].b;
      if (local && rng() % 2) {
        auto center = centers[rng() % 8];
        a = center.first;
        b = center.second;
      }
      int shift = 1 + rng() % (local ? 15 : (depth == 23 ? 22 : 19));
      int q = 1 << shift;
      int da = int(rng() % (q * 2 + 1)) - q, db = int(rng() % (q * 2 + 1)) - q;
      switch (rng() % 5) {
      case 0:
        da = 0;
        break;
      case 1:
        db = 0;
        break;
      case 2:
        da = -db;
        break;
      }
      if (int64_t(a) + da + int64_t(b) + db >= m.n || a <= -da || b <= -db)
        continue;
      a += da;
      b += db;
    }
    if (a <= 0 || b <= 0 || int64_t(a) + b >= m.n)
      continue;
    if (a > b)
      swap(a, b);
    if (!used.emplace(a, b).second)
      continue;
    if (t % tick == 0 && !bank.empty())
      cerr << t << " bank " << bank.size() << " best " << best << " low "
           << bank[0].cost << " " << bank[0].a << " " << bank[0].b << " cutoff "
           << bank.back().cost << endl;
    Col x = m.column(a, b);
    double score = 0;
    const double cutoff = depth == 23 ? 68 : (depth == 22 ? 43 : 28);
    ties.clear();
    fill(head.begin(), head.end(), -1);
    // Empirical cost for a tie grouped by the highest differing word bit.
    // This only orders/filters candidates. A zero requires all ties checked.
    constexpr double weights[24] = {0.0011,   0.001,    0.00094,  0.00081,
                                    0.00070,  0.00051,  0.00031,  0.00018,
                                    0.00009,  0.00005,  0.000026, 0.000013,
                                    0.000007, 0.000004, 0.000002};
    for (int i = 0; i < m.N && score < cutoff; i++) {
      int &r = head[x[i] & (buckets - 1)];
      for (int j = r; j >= 0 && score < cutoff; j = prev[j]) {
        if (x[i] != x[j])
          continue;
        int h = 31 - __builtin_clz(i ^ j);
        score += weights[h] + 0.000001;
        ties.emplace_back(i, j);
      }
      prev[i] = r;
      r = i;
    }
    if (score >= cutoff ||
        (int(bank.size()) >= cap && score > bank.back().cost * 1.15))
      continue;
    auto end = ties.end();
    for (int v : {1024, 64, 16})
      end = partition(ties.begin(), end,
                      [&](auto ij) { return (ij.first ^ ij.second) < v; });
    for (const auto &e : bank) {
      int bad = 0;
      for (auto [i, j] : ties)
        if (e.x[i] == e.x[j] && ++bad >= best)
          break;
      if (bad < best) {
        best = bad;
        cout << "best " << bad << " " << seed << " " << t << " " << a << " "
             << b << " " << e.a << " " << e.b << " costs " << score << " "
             << e.cost << endl;
        if (!best)
          return;
      }
    }
    if (int(bank.size()) < cap || score < bank.back().cost) {
      x.shrink_to_fit();
      bank.push_back({score, a, b, std::move(x)});
      sort(bank.begin(), bank.end(),
           [](auto &l, auto &r) { return l.cost < r.cost; });
      if (int(bank.size()) > cap)
        bank.pop_back();
    }
  }
}

int main(int argc, char **argv) {
  if (argc == 7 && string(argv[6]) == "local") {
    if (stoi(argv[1]) != 23 || stoi(argv[2]) != 2080136521 || stoi(argv[5]) <= 0)
      return 1;
    optimize(stoi(argv[3]), stoi(argv[4]), stoi(argv[5]), 23, 2080136521, true);
    return 0;
  }
  if (argc == 7 && string(argv[6]) == "repair") {
    int depth = stoi(argv[1]);
    if (depth < 20 || depth > 23 || stoi(argv[5]) <= 0 || stoi(argv[2]) < 1)
      return 1;
    optimize(stoi(argv[3]), stoi(argv[4]), stoi(argv[5]), depth, stoi(argv[2]));
    return 0;
  }
  if (argc < 6)
    return 1;
  bool top = argc == 7 && string(argv[6]) == "T";
  Counts m(stoi(argv[1]), stoi(argv[2]), top);
  if (string(argv[3]) == "column") {
    auto v = m.column(stoi(argv[4]), stoi(argv[5]));
    cout.write(reinterpret_cast<const char *>(v.data()),
               v.size() * sizeof(int));
  } else if ((top || argc == 6 || (argc == 7 && string(argv[6]) == "even")) &&
             stoi(argv[5]) > 0)
    search(m, stoi(argv[3]), stoi(argv[4]), stoi(argv[5]), argc == 7 && !top);
  else
    return 1;
}
