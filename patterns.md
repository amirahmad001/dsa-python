1. Concatenation of Array - we can use extend method (that returns None), + , * 2 or two for loop
2. Contains Duplicate - we can use hash map(dictionary in python) technique and iterate over loop OR we can just use set and compare length of both
3. Valid Anagram - we can use hashmap to store once and for other string just delete if nothing left at last its anagram or we can compare by sorting
4. Two Sum - first iterate over nums and checked if target - nums[i] already exist in hashmap if yes returned that key value and i else stored for later check
5. Majority Element - Moore's Voting Algorithm for reducing space or we can use hashing 
6. Group Anagram - we cant use list as dict key so make it tuple(the count of each number using list of 26 size) and then store all values against keys and then at  list return all values of dict
7.Top K Frequent Elements - we can use hmap and sort them in reverse with values OR we can use a freq counter list that will keep value based on their occurance like if [1,2,2,3] 1 and occurs once it will stay in index 1. this is called as bucket sort algo
8. Product of array except self -  find pref and suff in diff array and then iterate through loop and insert suff and pref prod except that elementhandling length 0 and n OR need to reduce space
9. Longest Consecutive Sequence - we can have a start of seq by checking if num[i] -1 exist or not if yes then its not start so we skip if it doesnt present then its start and we can continue cheking max lngth of sequence
10. Valid Palindrome - use two pointer move  both direction and compare
11. Reverse String - use two pointer(we dont need temp in python just swap simultenuosly) or stack also we can use
12.Merge Sorted Array- When merging in-place with extra space at the end, compare from the largest elements and fill from right to left. Maintain the invariant that everything to the right of last is already correctly placed. OR we can use extra array but not good
13. Move Zeroes - Two Pointers — Slow/Fast Pointer (In-place Compaction)
  - Use a fast pointer to scan every element and a slow pointer (insert) to track the position where the next valid element belongs.
  - When the fast pointer finds a non-zero element, place it at the slow pointer and advance the slow pointer; this preserves the relative order and avoids extra s          pace.
13. Two Sum II - Input Array Is Sorted - Use Two pointer OR we can use hasmap
14. 3Sum - sort the array and then iterate over loop and using two sum approach find triplet
15. Valid Sudoku - check all row,col and 3*3 matrix
16. Sort Colors - store freq in an array of const size and then put same in original array using that counter
17. Container With Most Water - use two pointer and decrease which has lower height after each comparison
18. Running Sum of 1d Array - start from 1 and calculate i + (i-1) values
19. Find Pivot Index - we can use two loop OR we can get sum of array and check on every elem while looping if excluding that   elem both side equal or not
20. Range Sum Query Immutable -Precompute cumulative sums; for any range, subtract the prefix sum before left from the prefix    sum at right.
