class Solution {
public:

    string encode(vector<string>& strs) {
        if (strs.size() == 0) {
            return "";
        }

        string e = "";
        for (string s: strs) {
            int length = s.size();
            e += to_string(length) + "#" + s;
        }

        return e;
    }

    vector<string> decode(string s) {
        if (s.size() == 0) {
            return {};
        }

        vector<string> d;
        int left = 0, right = 0;
        while (right < s.size()) {
            while (s[right] != '#') {
                right++;
            }

            int length = stoi(s.substr(left, right - left));
            left = right + 1;
            d.push_back(s.substr(left, length));
            right += length + 1;
            left = right;
        }

        return d;
    }
};
