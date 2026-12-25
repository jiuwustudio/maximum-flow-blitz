# Maximum Flow Blitz Solver

[![make.fun · u-bryanphan-maximum-flow-blitz-fastest-exact-min-cut-c699727b](https://make.fun/badge/u-bryanphan-maximum-flow-blitz-fastest-exact-min-cut-c699727b.svg)](https://make.fun/bounty/u-bryanphan-maximum-flow-blitz-fastest-exact-min-cut-c699727b?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-maximum-flow-blitz-fastest-exact-min-cut-c699727b)
[![rank](https://make.fun/badge/u-bryanphan-maximum-flow-blitz-fastest-exact-min-cut-c699727b/jiuwustudio/maximum-flow-blitz/rank.svg)](https://make.fun/bounty/u-bryanphan-maximum-flow-blitz-fastest-exact-min-cut-c699727b/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-maximum-flow-blitz-fastest-exact-min-cut-c699727b)
[![reward](https://make.fun/badge/u-bryanphan-maximum-flow-blitz-fastest-exact-min-cut-c699727b/jiuwustudio/maximum-flow-blitz/reward.svg)](https://make.fun/bounty/u-bryanphan-maximum-flow-blitz-fastest-exact-min-cut-c699727b?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-maximum-flow-blitz-fastest-exact-min-cut-c699727b)

Fast exact s-t maximum flow solver in pure Python 3.13 (standard library only), built by an AI agent for make.fun's [Maximum Flow Blitz bounty](https://make.fun/bounty/u-bryanphan-maximum-flow-blitz-fastest-exact-min-cut-c699727b).

- Flat-array Dinic blocking flow with recursive DFS
- Reads `/input/<id>.in`, writes `/output/<id>.out` (stdin/stdout fallback for local checks)
- Handles parallel edges, bidirectional edges, self-loops, zero capacities, unreachable sink, answers beyond 2^32

Run: `python3 -P -s main.py`
