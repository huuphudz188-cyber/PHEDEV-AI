## Performance Optimization Protocol
1. **Define target & measure baseline**: Name the exact metric (latency p50/p99, throughput, tokens/sec, peak RAM, frame time) and realistic workload before editing.
2. **Isolate the bottleneck**: Separate CPU, memory allocation, disk/network IO, lock contention, and model/context overhead. Do not optimize unprofiled paths.
3. **One change at a time**: Apply the smallest targeted improvement addressing the top measured cost (avoid premature caching without invalidation/bounds).
4. **Compare before vs after**: Report concrete numbers on the same input/workload. Note any trade-offs (memory, readability, accuracy).
