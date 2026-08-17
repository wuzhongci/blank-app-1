import numpy as np

# Data from the screenshot
hai = [56,62,42,92,32,64,49,24,57,44,58,68,51,50,64,58,48,52,50,44,48,59,45,52,46,50,51,47,47,47,54,48,46,57,41]
ges = [38,28,33,32,35,24,35,31,32,33,26,34,30,34,36,28,34,32,33,34,35,28,31,33,28,30,31,31,24,24,28,29,33,27,28]
bshs = [68,39,40,84,72,65,58,43,52,57,61,59,64,58,55,56,56,63,60,62,58,53,57,64,61,54,61,58,59,62,60,64,61,49,57]

print(f"HAI: n={len(hai)}, min={min(hai)}, max={max(hai)}, median={np.median(hai):.1f}, mean={np.mean(hai):.1f}")
print(f"GSES: n={len(ges)}, min={min(ges)}, max={max(ges)}, median={np.median(ges):.1f}, mean={np.mean(ges):.1f}")
print(f"BSHS: n={len(bshs)}, min={min(bshs)}, max={max(bshs)}, median={np.median(bshs):.1f}, mean={np.mean(bshs):.1f}")
print()

# Quartiles
print("HAI quartiles:", np.percentile(hai, [25,50,75]))
print("GSES quartiles:", np.percentile(ges, [25,50,75]))
print("BSHS quartiles:", np.percentile(bshs, [25,50,75]))


# Test classification with adjusted thresholds based on actual data

def classify(h, g, b):
    """
    h=HAI, g=GSES, b=BSHS
    Returns: persona_id, persona_name
    """
    # GSES: high>=33, mid=28-32, low<=27
    # BSHS: low_barrier<=55, mid=56-62, high_barrier>=63
    # HAI: low<=46, mid=47-57, high>=58
    
    g_level = 'high' if g >= 33 else ('mid' if g >= 28 else 'low')
    b_level = 'low' if b <= 55 else ('mid' if b <= 62 else 'high')  # low=low barrier
    h_level = 'low' if h <= 46 else ('mid' if h <= 57 else 'high')
    
    # 1. 效能先锋: C高, M高(低障碍), O高
    if g_level == 'high' and b_level == 'low':
        return 0, "效能先锋"
    
    # 2. 孤岛守望者: C高, M低(高障碍), HAI中高
    if g_level == 'high' and b_level == 'high' and h_level in ('mid', 'high'):
        return 1, "孤岛守望者"
    
    # 3. 迷途求索者: C低, M高(低障碍), HAI中高
    if g_level == 'low' and b_level == 'low' and h_level in ('mid', 'high'):
        return 2, "迷途求索者"
    
    # 4. 困兽之斗: C低, M低(高障碍), HAI高
    if g_level == 'low' and b_level == 'high' and h_level == 'high':
        return 3, "困兽之斗"
    
    # 5. 矛盾行者: C中, M中, HAI中/高 (catch remaining)
    if g_level == 'mid' and b_level == 'mid':
        return 4, "矛盾行者"
    
    # Edge cases - assign to closest
    # High GSES + mid BSHS -> 效能先锋倾向
    if g_level == 'high' and b_level == 'mid':
        return 0, "效能先锋"
    
    # Low GSES + mid BSHS -> 迷途求索者倾向  
    if g_level == 'low' and b_level == 'mid':
        return 2, "迷途求索者"
    
    # Mid GSES + low BSHS -> 效能先锋倾向
    if g_level == 'mid' and b_level == 'low':
        return 0, "效能先锋"
    
    # Mid GSES + high BSHS -> 孤岛守望者倾向
    if g_level == 'mid' and b_level == 'high' and h_level in ('mid', 'high'):
        return 1, "孤岛守望者"
    
    # Low GSES + high BSHS + mid HAI -> 困兽之斗
    if g_level == 'low' and b_level == 'high':
        return 3, "困兽之斗"
    
    # Default
    return 4, "矛盾行者"

# Classify all data
results = []
for h, g, b in zip(hai, ges, bshs):
    pid, pname = classify(h, g, b)
    results.append((h, g, b, pid, pname))

from collections import Counter
counts = Counter([r[4] for r in results])
print("Classification distribution:")
for name, count in counts.items():
    print(f"  {name}: {count}")

print("\nDetailed breakdown:")
for r in results:
    print(f"  HAI={r[0]:2d}, GSES={r[1]:2d}, BSHS={r[2]:2d} -> {r[4]}")

# Let's also compute some stats per group for the widget
import numpy as np

groups = {name: [] for name in ["效能先锋", "孤岛守望者", "迷途求索者", "困兽之斗", "矛盾行者"]}
for h, g, b, pid, pname in results:
    groups[pname].append((h, g, b))

print("Group statistics:\n")
for name, vals in groups.items():
    if not vals:
        continue
    hs = [v[0] for v in vals]
    gs = [v[1] for v in vals]
    bs = [v[2] for v in vals]
    print(f"{name} (n={len(vals)}):")
    print(f"  HAI: {min(hs)}-{max(hs)}, avg={np.mean(hs):.1f}")
    print(f"  GSES: {min(gs)}-{max(gs)}, avg={np.mean(gs):.1f}")
    print(f"  BSHS: {min(bs)}-{max(bs)}, avg={np.mean(bs):.1f}")
    print()
