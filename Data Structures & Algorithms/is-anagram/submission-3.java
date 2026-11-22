class Solution {
    public boolean isAnagram(String s, String t) {
        if (s.length() != t.length()) {
            return false;
        }

        Map<Character, Integer> map = new HashMap<>();
        for (Character c : s.toCharArray()) {
            if (!map.containsKey(c)) {
                map.put(c, 1);
            } else {
                Integer n = map.get(c);
                map.put(c, n + 1);
            }
        }

        for (Character c : t.toCharArray()) {
            if (!map.containsKey(c)) {
                return false;
            }

            Integer n = map.get(c);
            map.put(c, n - 1);
        }

        for (Map.Entry<Character, Integer> entry : map.entrySet()) {
            if (entry.getValue() != 0) {
                return false;
            }
        }

        return true;
    }
}
