#include <string>
#include <vector>

class Solution {
public:
    std::vector<std::string> generateParenthesis(int n) {
        std::vector<std::string> result;
        std::string current;
        current.reserve(2 * n);

        backtrack(n, 0, 0, current, result);
        return result;
    }

private:
    void backtrack(int n, int open_count, int close_count,
                   std::string& current, std::vector<std::string>& result) {
        if (static_cast<int>(current.size()) == 2 * n) {
            result.push_back(current);
            return;
        }

        if (open_count < n) {
            current.push_back('(');
            backtrack(n, open_count + 1, close_count, current, result);
            current.pop_back();
        }

        if (close_count < open_count) {
            current.push_back(')');
            backtrack(n, open_count, close_count + 1, current, result);
            current.pop_back();
        }
    }
};