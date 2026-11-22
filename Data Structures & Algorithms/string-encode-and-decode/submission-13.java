class Solution {

    public String encode(List<String> strs) {
        if (strs.isEmpty()) {
            return "";
        }

        StringBuilder e = new StringBuilder("");
        for (String s : strs) {
            e.append(s.length());
            e.append("#");
            e.append(s);
        }

        return e.toString();
    }

    public List<String> decode(String str) {
        if (str.length() == 0) {
            return new ArrayList<>();
        }
        
        List<String> d = new ArrayList<>();
        int left = 0, right = 0;
        while (right < str.length()) {
            while (right < str.length() && str.charAt(right) != '#') {
                right++;
            }
            int n = Integer.parseInt(str.substring(left, right));
            left = right + 1;
            right += n + 1;
            d.add(str.substring(left, right));
            left = right;
        }

/*

5#World

*/

        return d;
    }
}
