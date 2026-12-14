// Bounded discovery only. Each success must pass src/pell_join.py.
#include "pell_counts.hpp"
#include <iostream>
#include <random>
#include <set>
using pell::Col;
using pell::Pair;

struct Probe {
  int score, a, b;
  Col x;
};

int main(int argc, char **argv) {
  if (argc != 7) {
    std::cerr << "depth prime seed proposals capacity percent_p\n";
    return 2;
  }
  int d = std::stoi(argv[1]), n = std::stoi(argv[2]);
  std::mt19937 rng(std::stoul(argv[3]));
  int limit = std::stoi(argv[4]), cap = std::stoi(argv[5]), pct = std::stoi(argv[6]);
  if (d < 2 || d > 20 || limit < 1 || cap < 1 || pct < 0 || pct > 100)
    return 2;
  pell::Counts m(d, 0, 0);
  if (n < m.width[d][0] || n > 3*m.p[d]) return 2;
  std::vector<Probe> bank;
  std::set<Pair> used;
  std::vector<Pair> ties;
  int best = 10;
  for (int t = 0; t < limit; ++t) {
    if (t % 1000 == 0)
      std::cerr << "S" << d << " draw " << t << " best (capped at 10) " << best << std::endl;
    // -p or -2p makes a cross-join occurrence impossible by PM1.
    unsigned roll = rng();
    int mult = pct == 50 ? 1 + int(roll % 2) : (int(roll % 100) < pct ? 1 : 2);
    int span = n - mult*m.p[d];
    int a = 1 + rng() % (span/2), b = span - a;
    if (!used.emplace(a, b).second) continue;
    auto x = m.column(a, b);
    auto [lo, hi] = std::minmax_element(x.begin(), x.end());
    if (*hi - *lo < m.N/12) continue;
    Col head(*hi - *lo + 1, -1), prev(m.N);
    ties.clear();
    int score = 0;
    for (int i = 0; i < m.N && score < 100*m.N; ++i) {
      int &r = head[x[i] - *lo];
      for (int j = r; j >= 0 && score < 100*m.N; j = prev[j]) {
        int diff = i ^ j;
        score += 1 + 2*(diff < 256) + 3*(diff < 32);
        ties.emplace_back(i,j);
      }
      prev[i] = r;
      r = i;
    }
    if (score >= 100*m.N) continue;
    auto mid = std::partition(ties.begin(),ties.end(),[](Pair e){return (e.first ^ e.second) < 1024;});
    std::partition(ties.begin(),mid,[](Pair e){return (e.first ^ e.second) < 64;});
    for (const auto &e : bank) {
      int bad = 0;
      for (auto [i,j] : ties)
        if (e.x[i] == e.x[j] && ++bad >= best) break;
      if (bad < best) {
        best = bad;
        std::cout << d << " " << n << " " << t << " " << bad << " " << a
                  << " " << b << " " << e.a << " " << e.b << std::endl;
        if (!best) return 0;
      }
    }
    if (int(bank.size()) < cap || score < bank.back().score) {
      bank.push_back({score,a,b,std::move(x)});
      std::sort(bank.begin(),bank.end(),[](auto &i,auto &j){return i.score < j.score;});
      if (int(bank.size()) > cap) bank.pop_back();
    }
  }
  std::cerr << "Budget exhausted without a witness\n";
  return 1;
}
