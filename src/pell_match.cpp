// S23 search. Keep exact pairs of tied words within each 1024-word block.
// Invert these lists in cache-sized chunks to screen all combinations.
#include "pell_counts.hpp"
#include <atomic>
#include <fstream>
#include <iostream>
#include <random>
#include <set>
#include <thread>
#include <tuple>

using namespace std;
using pell::Col;
using pell::Counts;
using pell::Pair;

constexpr int depth = 23, prime = 2080136521;
constexpr int size23 = 1 << (depth - 1), width23 = 1024;
constexpr int blocks = size23 / width23;

struct Profile {
  int a, b;
  int cost = 0;
  vector<uint32_t> ties;
  vector<int> start;

  void measure(Counts &m) {
    const Col x = m.column(a, b);
    // Search priority only, based on the earlier S23 tie histograms.
    // Heights 0..9 are the differing bits within a single block.
    constexpr int price[10] = {500, 420, 375, 310, 236, 162, 110, 70, 40, 24};
    int head[4096], prev[width23];
    start.resize(blocks + 1);
    ties.reserve(140000);
    for (int block = 0; block < blocks; block++) {
      start[block] = int(ties.size());
      fill_n(head, 4096, -1);
      const auto *v = x.data() + block * width23;
      for (int i = 0; i < width23; i++) {
        int &old = head[v[i] & 4095];
        for (int j = old; j >= 0; j = prev[j]) {
          if (v[i] != v[j])
            continue;
          cost += price[31 - __builtin_clz(i ^ j)];
          ties.push_back(i * width23 + j);
          if (cost > 20000000 || ties.size() > 210000) {
            cost = INT32_MAX;
            return;
          }
        }
        prev[i] = old;
        old = i;
      }
    }
    start[blocks] = int(ties.size());
  }
};

bool full(Pair first, Pair second) {
  Counts m(depth, prime, 0);
  auto x = m.column(first.first, first.second),
       y = m.column(second.first, second.second);
  Col head(1 << 23, -1), prev(m.N);
  for (int i = 0; i < m.N; i++) {
    unsigned h = (uint32_t(x[i]) * 2654435761u + uint32_t(y[i])) >> 9;
    for (int j = head[h]; j >= 0; j = prev[j]) {
      if (x[i] == x[j] && y[i] == y[j]) {
        cout << " tie " << j << " " << i << endl;
        return false;
      }
    }
    prev[i] = head[h];
    head[h] = i;
  }
  cout << " complete" << endl;
  return true;
}

// Within a block, key i*1024+j represents exactly one unordered pair.
// A shared key in that same block permanently disqualifies two probes.
// A survivor still has to pass full(), which also sees cross-block ties.
bool screen(const vector<Profile> &bank, int past) {
  const int n = bank.size();
  vector<unsigned char> skip(n * n);
  vector<int> head(width23 * width23, -1), next, who, keys;
  for (int b = 0; b < blocks; b++) {
    next.clear();
    who.clear();
    keys.clear();
    for (int i = 0; i < n; i++) {
      auto &p = bank[i];
      for (int k = p.start[b]; k < p.start[b + 1]; k++) {
        int key = p.ties[k];
        if (i >= past)
          for (int t = head[key]; t >= 0; t = next[t])
            skip[i * n + who[t]] = 1;
        next.push_back(head[key]);
        keys.push_back(key);
        head[key] = int(who.size());
        who.push_back(i);
      }
    }
    for (int k : keys)
      head[k] = -1;
  }
  for (int i = past; i < n; i++)
    for (int j = 0; j < i; j++)
      if (!skip[i * n + j]) {
        auto &x = bank[i], &y = bank[j];
        cout << "survivor " << i << " " << j << " " << x.a << " " << x.b << " "
             << y.a << " " << y.b << flush;
        if (full({x.a, x.b}, {y.a, y.b}))
          return true;
      }
  return false;
}

int main(int argc, char **argv) {
  if (argc != 5) {
    cerr << "usage: pell_match SEED LIMIT WORKERS LOG" << endl;
    return 1;
  }
  int seed = stoi(argv[1]), limit = stoi(argv[2]), workers = stoi(argv[3]);
  if (limit < 1 || limit > 8000 || workers < 1 || workers > 8)
    return 1;
  mt19937 rng(seed);
  const vector<Pair> centers = {
      {622542335, 714505535}, {616154434, 798381285}, {607207098, 799882551},
      {605721072, 800192235}, {607208857, 799881541}, {615920602, 798380878},
      {607208859, 799881399}, {685350205, 806991604}, {616791834, 795208978}};
  vector<Profile> bank;
  vector<tuple<int, int, int>> ranks;
  set<Pair> seen;
  ofstream out(argv[4]);
  if (!out)
    return 1;
  int tested = 0, past = 0;
  while (tested < limit) {
    int count = min(100, limit - tested);
    vector<Profile> batch(count);
    for (auto &p : batch) {
      for (;;) {
        int a, b;
        if (seen.size() < centers.size()) {
          tie(a, b) = centers[seen.size()];
        } else if (rng() % 4 == 0) {
          a = 500000000 + rng() % 300000000;
          b = 570000000 + rng() % 250000000;
        } else {
          if (ranks.empty() || rng() % 4 == 0)
            tie(a, b) = centers[rng() % centers.size()];
          else
            tie(ignore, a, b) = ranks[rng() % min<size_t>(ranks.size(), 40)];
          int scale = 1 << (2 + rng() % 21);
          a += int(rng() % (2 * scale + 1)) - scale;
          b += int(rng() % (2 * scale + 1)) - scale;
        }
        if (a > b)
          swap(a, b);
        if (a < 1 || int64_t(a) + b >= prime || !seen.emplace(a, b).second)
          continue;
        p.a = a;
        p.b = b;
        break;
      }
    }
    atomic<int> pos{0};
    vector<thread> pool;
    for (int w = 0; w < workers; w++)
      pool.emplace_back([&]() {
        Counts m(depth, prime, 0);
        m.cache_limit = 19;
        for (;;) {
          int i = pos++;
          if (i >= count)
            break;
          batch[i].measure(m);
        }
      });
    for (auto &t : pool)
      t.join();
    for (auto &p : batch) {
      out << p.a << " " << p.b << " " << p.cost << "\n";
      if (p.cost == INT32_MAX)
        continue;
      ranks.emplace_back(p.cost, p.a, p.b);
      bank.push_back(std::move(p));
    }
    tested += count;
    out.flush();
    sort(ranks.begin(), ranks.end());
    if (ranks.empty())
      continue;
    auto [cost, a, b] = ranks.front();
    cerr << tested << " kept " << bank.size() << " min " << cost << " " << a
         << " " << b << endl;
    if (tested == limit || int(bank.size()) >= max(360, past + 600)) {
      if (screen(bank, past))
        return 0;
      past = bank.size();
    }
  }
  cout << "finished without witness" << endl;
}
