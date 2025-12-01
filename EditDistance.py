# Ashley Grafner
# 11/24/2025
# CS 4720: Algorithms, HW 7 Question 5c

# The edit distance of two strings s1 and s2 is defined as the minimum number of character
# There are three different options to change s1 into s2.
    # change a letter
    # insert a letter
    # delete a letter

# For part 5(c):
    # Implement the algorithm in a language of your choice (Python)
    # Then run it on at least 5 pairs of input strings and show the output

#dp[i][j] represents the minimum number of edits required to convert the first i characters of s1 into the first j characters of s2.
# The table is initialized with base cases:
    #transforming an empty string into a string of length j requires j insertions
    #transforming a string of length i into an empty string requires i deletions.
#Then, for each character in both strings we find the cost of the three possible operations:
    #deleting a character from s1
    #inserting a character into s1
    #substituting a character
#After filling the table, dp[m][n] contains the minimum number of edits needed to convert the entire string s1 into s2

# edit_distance method takes parameters of s1 and s2 which are our two strings:
def edit_distance(s1, s2):
    # ------------------------------------------------------------------------------------------
    # PART 1: FIND THE LENGTHS OF THE TWO STRINGS s1 and s2:
    m = len(s1)  # Length of first string that is entered
    n = len(s2)  # Length of second string that is entered

    # ------------------------------------------------------------------------------------------
    # PART 2: CREATE A DP TABLE INITIALIZED WITH 0s:
    # Create a DP table of size (m+1) x (n+1)
        # Row i = first i characters of s1 (a prefix)
        # Column j = first j characters of s2 (a prefix)
    # We start counting prefixes from 0 (the empty prefix).
        # Rows go from 0 to m, which is m+1 rows.
        # Columns go from 0 to n, which is n+1 columns.
    # dp[i][j] will store the minimum edit distance between:
        #  the first i characters of s1
        #  the first j characters of s2
    # i = 0 or j = 0 means that either s1 or s2 is an empty string.

    dp = []  # this initializes dp to a empty list that will become our 2D list filled with zeros

    for i in range(m + 1):
        # 1. We are making each row of our table one by one.
        #    'i' is the row number. Each row represents the first i characters of s1.
        #    We use m+1 because we also include row 0 (empty string).

        row = [0] * (n + 1)
        # 2. We create a new row that has n+1 columns.
        #    Each column represents the first j characters of s2.
        #    We start with zeros because we haven't calculated anything yet.
        #    Example: if n = 3, row = [0, 0, 0, 0] j=0..1..2..3

        dp.append(row)
        # 3. Add this row to our DP table.
        #    After the loop finishes, dp will be a table of size (m+1) x (n+1)
        #    filled with zeros to then be updated later

    # ------------------------------------------------------------------------------------------
    # PART 3: Initialize BASE CASES for EMPTY STRINGS for either s1 or s2:

    # Base case 1: If s2 is empty, we must delete all characters of s1
    # s1 = "cat"  # i=3
    for i in range(m + 1):
        dp[i][0] = i  # cost = number of deletions

    # Base case 2: If s1 is empty, we must insert all characters of s2
    # s2 = "cats"  # j=4
    for j in range(n + 1):
        dp[0][j] = j  # cost = number of insertions

    # ------------------------------------------------------------------------------------------
    # PART 4: Fill in the DP table by looping over all chars for s1 and s2 strings
    for i in range(1, m + 1):  # Loop over characters of s1
        for j in range(1, n + 1):  # Loop over characters of s2

            # Check if the current characters are the same:
            # The DP table starts at 0 to include empty strings.
            # But string indices start at 0 in Python.
            # Need to subtract 1 to match the last character of the prefix of length i or j:
            if s1[i - 1] == s2[j - 1]:  # If the characters in s1 and s2 are equal
                cost = 0  # No substitution needed
            else:
                cost = 1  # Substitution needed

    # ------------------------------------------------------------------------------------------
    # PART 5: Find costs if the strings are NOT the same for different options:

            # -------------------------------
            # 1. DELETE a character from s1
            # -------------------------------
            # If we delete the last character of the current prefix of s1,
            # then the edit distance for dp[i][j] is:
            #    the edit distance of dp[i-1][j] (s1 missing last char (s))
            #    plus 1 for the deletion operation that is added to the cost
            delete_cost = dp[i - 1][j] + 1 # Delete the last character from the current prefix of s1
            # EXAMPLE STRINGS:
            # s1 = "cats", s2 = "cat", i=4, j=3
            # +1 cost because we have to delete 's' to make cats to cat

            # -------------------------------
            # 2. INSERT a character into s1
            # -------------------------------
            # If we insert a character to the current prefix of s1 to match s2,
            # then the edit distance for dp[i][j] is:
            #    the edit distance of dp[i][j-1] (s1[0..i-1] vs s2 without last char)
            #    plus 1 for the insertion operation
            insert_cost = dp[i][j - 1] + 1 #Insert a character at the end of s1 so it matches s2
            # EXAMPLE STRINGS:
            # s1 = "cat", s2 = "cats", i=3, j=4
            # +1 because we insert 's' to make "cat" to "cats"

            # -------------------------------
            # 3. SUBSTITUTE a character in s1
            # -------------------------------
            # If the last characters of s1 and s2 are different,
            # We can substitute s1[i-1] with s2[j-1] (last char of s1 with last char of s2)
            # Cost:
            #    the edit distance of dp[i-1][j-1] (both strings without last char)
            #    plus the cost (0 if characters match, 1 if they are different)
            substitute_cost = dp[i - 1][j - 1] + cost # Replace the last character of s1 with the last character of s2 (only if they are different)
            # EXAMPLE STRINGS:
            # s1 = "cat", s2 = "car", i=3, j=3
            # We can see that we have same length but t != r
            # Therefore cost +1 to change the character

            # Take the minimum cost of the three operations
            dp[i][j] = min(delete_cost, insert_cost, substitute_cost)
            # dp[i][j] = minimum number of edits needed to convert:
            # Takes parameters considering all three possible operations for possible cost

    return dp[m][n]  # minimum edit distance for the whole string

# Testing examples to show edit distance between two strings for insert, delete, substitutions
print("\nFive pairs of input strings and the output: ")
print(edit_distance("sport", "sort"))  #1 (insert p)
print(edit_distance("cats", "cat"))  #1 (delete s)
print(edit_distance("monkey", "funky"))  #3 (substitute m with f, substitute o with u , delete e)
print(edit_distance("stop", "hop"))  #2 (delete s, substitute t with h)

print("\nBasic functionality with 4 letter word: ")
print(edit_distance("", "Cost"))  #4 (insert C, insert o, insert s, insert t)
print(edit_distance("Cost", ""))  #4 (delete C, delete o, delete s, delete t)