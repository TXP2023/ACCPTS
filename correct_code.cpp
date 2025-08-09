#include<iostream>
using namespace std;
long long n, m, l, r, x, s[100010], f[100010][10], q[100010];//这里要注意开longlong
int main()
{
	cin >> n >> m;
	for (int i = 1;i <= n;i++) scanf("%lld", &x), s[i] = s[i - 1] + x;//求前缀和
	l = r = 1;
	for (int i = 1;i <= n;i++)
	{
		f[i][0] = max(f[i - 1][0], f[i - 1][1]);//方程
		while (q[l] < i - m && l <= r) l++;//维护队首
		f[i][1] = f[q[l]][0] - s[q[l]] + s[i];//方程
		while (f[i][0] - s[i] > f[q[r]][0] - s[q[r]]) r--;//维护队尾
		r++;q[r] = i;
	}
	cout << max(f[n][0], f[n][1]); //最后不要忘了再比较
	return 0;
}
