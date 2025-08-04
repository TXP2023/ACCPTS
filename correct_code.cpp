#include<queue>
#include <stdio.h>
using namespace std;
const int N = 7232, M = 3e5 + 7232;
int n, m, k, x, y;
int a[N], b[N], c[N], t[N];
long long ans;
int vis[N];
struct hl {
    int v, nxt;
}e[M];
int h[N], cnt;
void add(int u, int v)
{
    e[++cnt].v = v;e[cnt].nxt = h[u];h[u] = cnt;
}
struct len {
    int id, d;
    bool operator < (const len& x) const {
        return id > x.id;
    }
}tmp;
priority_queue<len> q;
priority_queue<int, vector<int>, greater<int> > p;
int mx(int x, int y)
{
    return x > y ? x : y;
}
int main()
{
    scanf("%d%d%d", &n, &m, &k);
    for (int i = 1;i <= n;i++) scanf("%d%d%d", &a[i], &b[i], &c[i]), t[i] = i;//自己当然可以占领自己
    for (int i = 1;i <= m;i++)
    {
        scanf("%d%d", &x, &y);
        add(x, y);
        t[y] = mx(t[y], x);//求最大占领点
    }
    for (int i = 1;i <= n;i++) q.push({ t[i], c[i] });
    for (int i = 1;i <= n;i++)
    {
        while (k < a[i])
        {
            if (p.empty())
            {
                printf("-1\n");
                return 0;
            }
            ans -= p.top();k++;//取最小的价值来换人
            p.pop();
        }
        k += b[i];
        while (!q.empty() && q.top().id == i)
        {
            tmp = q.top();q.pop();
            p.push(tmp.d);
            k--;ans += tmp.d;
        }
    }
    while (k < 0)
    {
        if (p.empty())
        {
            printf("-1\n");
            return 0;
        }
        ans -= p.top();k++;
        p.pop();
    }
    printf("%lld\n", ans);
}