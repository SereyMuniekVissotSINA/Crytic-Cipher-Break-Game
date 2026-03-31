# Cryptic Cipher Breaker - How to Play

## Welcome, Agent!

You are a top-level cryptanalyst who has intercepted a secret encoded message. Your mission is to crack the cipher and reveal the original message before your attempts run out.

##  Objective

Decode the encrypted message using your cryptanalysis tools. You have **5 attempts** to guess the complete message correctly.

##  Your Tools

You have access to four powerful tools in your cryptanalysis toolkit:

### 1. **Frequency Analyzer** 
- **What it does:** Shows you the most common letters in the encoded message
- **Why it's useful:** In English, some letters (like E, T, A) appear more frequently than others. This helps you make educated guesses about which encoded letters represent common English letters.
- **Pro tip:** Start with this tool to identify the most common characters!

### 2. **Try a Substitution**
- **What it does:** Lets you test your theory by temporarily replacing one letter with another throughout the message
- **How it works:** 
  - Enter the encoded letter you want to replace (e.g., 'Z')
  - Enter what you think it should be (e.g., 'A')
  - The message will display with your substitution in brackets: `[A]`
- **Why it's useful:** Test hypotheses without committing to a full guess

### 3. **Guess the Full Message**
- **What it does:** Submit your complete decoded message
- **What happens:**
  - If correct:  You win! Mission accomplished!
  - If wrong:  You lose one attempt
- **Use this when:** You're confident you've cracked the cipher pattern

### 4. **I give up!**
- **What it does:** Reveals the answer immediately
- **Use this when:** You're completely stuck (but where's the fun in that?)

##  Cipher Type

The messages are encoded using a **substitution cipher**, where each letter is consistently replaced by another letter throughout the entire message.

**Example:** If A→Z and B→Y, then "ABBA" would become "ZYYZ"

##  Strategy Guide

### Step-by-Step Approach:
1. **Start with Frequency Analysis** - Check which letters appear most often
2. **Make educated substitutions** - Common English letters (E, T, A, O, I, N) are good starting points
3. **Look for patterns** - Short words might be "AT", "THE", "IS", etc.
4. **Test your theories** with the substitution tool before making a full guess
5. **When confident**, submit your final answer

### Advanced Tips:
- Look for single-letter words (they're probably "A" or "I")
- Watch for double letters (common in English words)
- Consider word length patterns
- Remember that spaces are preserved in the encoded message

## Important Notes

- All tools except "Guess the Full Message" **do not** cost you attempts
- You can use the Frequency Analyzer and Substitution tools as many times as you need
- Only **incorrect final guesses** reduce your remaining attempts
- The game is case-insensitive - you can type in uppercase or lowercase

## Winning the Game

Successfully decode the message within your 5 attempts to complete your mission! Your performance as an agent depends on how quickly and efficiently you can break the cipher.

---

**Ready to begin?** Good luck, Agent. The security of the operation rests in your hands.

*Type `python cryptic_cipher.py` to start your mission!*
