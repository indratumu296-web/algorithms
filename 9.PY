
# Longest Common Subsequence (LCS)

str1 = "AGGTAB"
str2 = "GXTXAYB"

m = len(str1)
n = len(str2)

# Create DP table
dp = []

for i in range(m + 1):
    dp.append([0] * (n + 1))


# Fill DP table
for i in range(1, m + 1):

    for j in range(1, n + 1):

        if str1[i - 1] == str2[j - 1]:

            dp[i][j] = 1 + dp[i - 1][j - 1]

        else:

            dp[i][j] = max(
                dp[i - 1][j],
                dp[i][j - 1]
            )


# Length of LCS
lcs_length = dp[m][n]

# Find LCS string
i = m
j = n

lcs = ""

while i > 0 and j > 0:

    if str1[i - 1] == str2[j - 1]:

        lcs = str1[i - 1] + lcs

        i -= 1
        j -= 1

    elif dp[i - 1][j] > dp[i][j - 1]:

        i -= 1

    else:

        j -= 1


# Display result
print("String 1:", str1)
print("String 2:", str2)

print("Longest Common Subsequence:", lcs)

print("Length of LCS:", lcs_length)
