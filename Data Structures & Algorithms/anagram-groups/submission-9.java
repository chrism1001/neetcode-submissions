class Solution {
    public List<List<String>> groupAnagrams(String[] strs) {
        if (strs.length <= 1) {
            return new ArrayList<>(List.of(
                new ArrayList<>(List.of(strs))
            ));
        }

        Map<String, List<String>> map = new HashMap<>();

        for (String s : strs) {
            char[] charArray = s.toCharArray();
            Arrays.sort(charArray);
            String key = new String(charArray);

            if (!map.containsKey(key)) {
                List<String> arrayList = new ArrayList<>();
                arrayList.add(s);
                map.put(key, arrayList);
            } else {
                List<String> arrayList = map.get(key);
                arrayList.add(s);
                map.put(key, arrayList);
            }
        }

        List<List<String>> result = new ArrayList<>();
        for (Map.Entry<String, List<String>> entry : map.entrySet()) {
            result.add(entry.getValue());
        }

        return result;
    }
}
