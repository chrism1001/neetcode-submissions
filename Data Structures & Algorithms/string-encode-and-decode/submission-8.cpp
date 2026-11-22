class Solution {
public:

    string encode(vector<string>& strs) {
        if (strs.size() < 1) {
            return "";
        }

        string e = "";
        for (string s: strs) {
            e += to_string(s.size()) + '#' + s;
        }
        return e;
    }

    vector<string> decode(string s) {
        cout << s << endl;
        if (s.size() < 1) {
            return {};
        }

        vector<string> d;
        int left = 0, right = 0;
        while (right < s.size()) {
            while (right < s.size() && s[right] >= '0' && s[right] <= '9') {
                right++;
            }
            int length = stoi(s.substr(left, right - left));
            left = right + 1;
            d.push_back(s.substr(left, length));
            left += length;
            right = left;
        }
        return d;
    }
};
