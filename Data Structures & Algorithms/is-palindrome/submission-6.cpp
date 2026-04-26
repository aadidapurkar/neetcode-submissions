class Solution {
public:
    bool isPalindrome(string s) {

        string s2;
        for (char c : s) {
            if (isalnum(c)) {
                if (isalpha(c)) {
                    s2.push_back(tolower(c));
                } else {
                    s2.push_back(c);
                }
            }
        }

        int l = 0;
        int r = s2.size() - 1;
        while (l < r) {
            if (!(s2[l] == s2[r])) {
                cout << format("Mismatch L {} V {} | R {} V {}", l, s2[l], r, s2[r]) << endl;
                return false;
            }
            l += 1;
            r -= 1;
        }
        return true;
    }
};