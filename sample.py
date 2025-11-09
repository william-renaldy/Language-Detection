# import re

# def remove_tags(text):
#   """
#   This function removes all HTML-like tags from a given text string.

#   Args:
#     text: The text string containing HTML-like tags.

#   Returns:
#     A new string with the HTML-like tags removed.
#   """
#   pattern = r"<[^>]*>"
#   return re.sub(pattern, "", text)

# # Example usage
# text = ""
# cleaned_text = remove_tags(text)
# print(cleaned_text)  # Output: This is a paragraph with an example link and some bold text.

# cleaned_text = cleaned_text.split("।")
# with open("output.txt","w", encoding="utf8") as f:
#   f.write("\n".join(cleaned_text))


with open("kannada.txt", "r", encoding="utf8") as f:
    lines = f.readlines()

# Add the extra column header
lines.insert(0, "Text,Language")

# Combine lines with the extra column
data = "\n".join([line.strip() for line in lines])

# Write to CSV file
with open("output.csv", "w", encoding="utf8") as f:
    f.write(data)


