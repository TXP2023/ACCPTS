#include <iostream>
#include <vector>
#include <set>
#include <string>
#include <algorithm>

using namespace std;

// 记录敏感词的结构体
struct SensitiveWord {
    int level;
    string word;
};

int main() {
    int n, m; // 群聊记录数和敏感词数
    cin >> n >> m;

    // 存储敏感词
    vector<SensitiveWord> sensitive_words(m);
    for (int i = 0; i < m; i++) {
        cin >> sensitive_words[i].level >> sensitive_words[i].word;
    }

    // 存储聊天记录
    vector<pair<string, string>> records(n);
    for (int i = 0; i < n; i++) {
        cin >> records[i].first >> records[i].second; // 用户名和内容
    }

    int a, k; // 判定违规的敏感词数量阈值和群违规记录数阈值
    cin >> a >> k;

    // 判断给定等级下是否存在违规记录并返回违规用户
    bool found = false;
    for (int level = 1; level <= 10; level++) {  // 假设敏感词等级在 1 到 10 之间
        set<string> banned_users;  // 存储被封禁的用户名
        int violation_count = 0;   // 违规记录数

        for (const auto& record : records) {
            string user = record.first;
            string text = record.second;

            int sensitive_count = 0;  // 当前记录包含的敏感词数量
            for (const auto& word : sensitive_words) {
                if (word.level >= level && text.find(word.word) != string::npos) {
                    sensitive_count++;
                }
            }

            // 如果敏感词数量 >= a，则该记录违规
            if (sensitive_count >= a) {
                if (user == "litter") {
                    // 如果是自己违反规则，直接跳过当前等级
                    found = false;
                    break;
                }
                banned_users.insert(user);
                violation_count++;
            }
        }

        // 判断是否满足关闭条件
        if (violation_count >= k) {
            found = true;
            cout << level << endl;
            for (const string& user : banned_users) {
                cout << user << endl;
            }
            break;
        }
    }

    if (!found) {
        cout << "hehe" << endl;
    }

    return 0;
}
