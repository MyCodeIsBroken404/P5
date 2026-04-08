import pandas as pd

df = pd.read_csv('reviews_dataset.csv')
df['punctuation_and_digit_removal'] = df['review_text'].str.replace('[^A-Za-z ]+','',regex=True)
df['casefolding'] = df['punctuation_and_digit_removal'].str.lower()

new_df = pd.DataFrame()
new_df['review_text'] = df['review_text']
new_df['punctuation_and_digit_removal'] = df['punctuation_and_digit_removal']
new_df['casefolding'] = df['casefolding']
new_df['sentiment'] = df['sentiment']
print(new_df['punctuation_and_digit_removal'],new_df['casefolding'])
new_df.to_csv('cleaned.csv')