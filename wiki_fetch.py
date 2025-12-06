import wikipedia

def fetch_wikipedia_text(topic):
    try:
        # Get summary from Wikipedia
        summary = wikipedia.summary(topic)

        # Generate filename
        file_name = f"{topic}_info.txt"

        # Write text into .txt file
        with open(file_name, "w", encoding="utf-8") as file:
            file.write(summary)

        print(f"✔ Wikipedia explanation saved in '{file_name}'")

    except wikipedia.exceptions.DisambiguationError as e:
        print("⚠ Topic has multiple meanings. Try a more specific keyword.")
        print("Options:", e.options)

    except wikipedia.exceptions.PageError:
        print("❌ Topic not found on Wikipedia.")

    except Exception as err:
        print("⚠ Something went wrong:", err)


# User input
word = input("Enter a word to search on Wikipedia: ")
fetch_wikipedia_text(word)