---
tags:
  - Translated
---

# 数轴上线段并集的长度

给定 \(n\) 条数轴线段，每条由两个端点 \(l_i,r_i\) 表示，求这些线段并集的总长度。

## 扫描端点

将每条线段转化为两个事件：左端点使覆盖层数加一，右端点使覆盖层数减一。

将所有端点按坐标升序排序。扫描到当前坐标 \(x_i\) 时，如果前一段 \([x_{i-1},x_i]\) 被至少一条线段覆盖，就把长度加入答案：

\[
ans\mathrel{+}=x_i-x_{i-1}
\]

之后再处理当前坐标上的端点事件。

## 实现

~~~cpp
long long length_union(vector<pair<long long, long long>> seg) {
    vector<pair<long long, int>> events;

    for (auto [l, r] : seg) {
        if (l > r) swap(l, r);
        events.push_back({l, +1});
        events.push_back({r, -1});
    }

    sort(events.begin(), events.end());

    long long ans = 0;
    int cover = 0;
    long long prev = events.empty() ? 0 : events[0].first;

    for (int i = 0; i < (int)events.size();) {
        long long x = events[i].first;
        if (cover > 0) ans += x - prev;

        int delta = 0;
        while (i < (int)events.size() && events[i].first == x)
            delta += events[i++].second;

        cover += delta;
        prev = x;
    }
    return ans;
}
~~~

同一坐标上的事件先合并再更新覆盖数，因此端点相接不会产生正长度间隙。

## 复杂度

排序 \(2n\) 个端点需要 \(O(n\log n)\)，扫描端点为 \(O(n)\)，总时间复杂度为 \(O(n\log n)\)，空间复杂度为 \(O(n)\)。
