#TODO: GET THE VERB OUT OF CONTEXT AND THEN SEARCH
'''
import csv
import nltk
from django.shortcuts import render
from jedi import Project
from keybert import KeyBERT
from nltk.corpus import wordnet
from django.core.paginator import Paginator

nltk.download('wordnet')
nltk.download('omw-1.4')
kw_model = KeyBERT()
csv_link=[
    'ipc_sections.csv',
    'crpc_sections.csv',
    'cpc_sections.csv',
    'ida_sections.csv',
    'mva_sections.csv',
    'nia_sections.csv']
def home(request):
    return render(request,'home.html')

def count_words(text):
    return len(text.split())


def get_synonyms(word):
    synonyms = set()
    for syn in wordnet.synsets(word):
        for lemma in syn.lemmas():
            synonyms.add(lemma.name())
    return list(synonyms)

def extract_keywords(query):
    keywords = kw_model.extract_keywords(query, keyphrase_ngram_range=(1, 2), top_n=5)
    keywords = [kw[0] for kw in keywords]

    all_keywords = set(keywords)

    for word in keywords:
        print(word)
        all_keywords.update(get_synonyms(word))
    print(all_keywords)

    return list(all_keywords)

def print_csv_file(query,page=1):
    search_terms = []  # Initialize as an empty list


    if (count_words(query)) == 1:  # Check if the query has only one word
        search_terms.append(query.lower())  # If one word, just add that word (lowercase)
    else:
        search_terms = extract_keywords(query)  # Otherwise, extract keywords and synonyms


    results = []

    for link in csv_link:
        with open(f'C:\\Users\\rosha\\projects\\CODILATERAL\\hackathon\\{link}', mode='r', encoding='utf-8') as file:
            reader = csv.DictReader(file)
            print(f"Headers in {link}: {reader.fieldnames}")

    with open(f'C:\\Users\\rosha\\projects\\CODILATERAL\\hackathon\\{link}', mode='r', encoding='utf-8') as file:
            print(f"Trying to open: C:\\Users\\rosha\\projects\\CODILATERAL\\hackathon\\{link}")
            reader = csv.DictReader(file)
            for row in reader:
                text = f"{row.get('Description', '')} {row.get('Offense', '')}".lower()
                matched_terms = [term for term in search_terms if term.lower() in text]

                if matched_terms:
                    results.append({
                        "Section": row.get("Section", "N/A")if not row.get("Section")=='nan' else 'NA',
                        "Offense": row.get("Offense", "N/A") if not row.get("Offense")=='nan' else 'NA',
                        "Punishment": row.get("Punishment", "N/A") if not row.get("Punishment")=='nan' else 'NA',
                        "Description": row.get("Summary", "N/A").strip() if not row.get("Summary")=='nan' else 'NA',
                        "Matched_Keywords": ", ".join(matched_terms)
                    })
    paginator = Paginator(results, 8)
    page_obj = paginator.get_page(page)

    return page_obj

def search(request):
    query = str(request.GET.get('query', ''))
    page= request.GET.get('page', 1)
    results = print_csv_file(query,page)

    return render(request, "query.html", {'results': results, 'query': query})



'''

#TODO: GET THE VERB OUT OF CONTEXT AND THEN SEARCH

'''import csv
import nltk
from django.shortcuts import render
from jedi import Project
from keybert import KeyBERT
from nltk.corpus import wordnet
from django.core.paginator import Paginator

nltk.download('wordnet')
nltk.download('omw-1.4')
kw_model = KeyBERT()

def home(request):
    return render(request,'home.html')

def count_words(text):
    return len(text.split())

def search_view(request):
    query = request.GET.get('q', '')
    page_number = request.GET.get('page', 1)
    csv_file = 'ipc_sections.csv'
    word_count=len(query.split())
    page_obj = print_csv_file(csv_file, query,page_number)

    return render(request, 'query.html', {'page_obj': page_obj})

def get_synonyms(word):
    synonyms = set()
    for syn in wordnet.synsets(word):
        for lemma in syn.lemmas():
            synonyms.add(lemma.name())
    return list(synonyms)

def extract_keywords(query):
    keywords = kw_model.extract_keywords(query, keyphrase_ngram_range=(1, 2), top_n=5)
    keywords = [kw[0] for kw in keywords]

    all_keywords = set(keywords)

    for word in keywords:
        print(word)
        all_keywords.update(get_synonyms(word))
    print(all_keywords)

    return list(all_keywords)

def print_csv_file(csv_file, query,page=1):
    search_terms = []  # Initialize as an empty list


    if (count_words(query)) == 1:  # Check if the query has only one word
        search_terms.append(query.lower())  # If one word, just add that word (lowercase)
    else:
        search_terms = extract_keywords(query)  # Otherwise, extract keywords and synonyms


    results = []


    with open(csv_file, mode='r', encoding='utf-8') as file:
        reader = csv.DictReader(file)
        for row in reader:
            text = f"{row.get('Description', '')} {row.get('Offense', '')}".lower()
            matched_terms = [term for term in search_terms if term.lower() in text]

            if matched_terms:
                results.append({
                    "Section": row.get("Section", "N/A")if not row.get("Section")=='nan' else 'NA',
                    "Offense": row.get("Offense", "N/A") if not row.get("Offense")=='nan' else 'NA',
                    "Punishment": row.get("Punishment", "N/A"),
                    "Description": row.get("Summary", "N/A").strip() if not row.get("Summary")=='nan' else 'NA',
                    "Matched_Keywords": ", ".join(matched_terms)
                })
    paginator = Paginator(results, 8)
    page_obj = paginator.get_page(page)

    return page_obj

def search(request):
    query = str(request.GET.get('query', ''))
    page= request.GET.get('page', 1)
    results = print_csv_file("C:\\Users\\rosha\\projects\\roshan\\hackathon\\ipc_sections_summarized.csv", query,page)

    return render(request, "query.html", {'results': results, 'query': query})
'''

#TODO THIS WORKS BUT JUST HAVE IPC SECTIONS
'''
import csv
import nltk
from django.shortcuts import render
from keybert import KeyBERT
from nltk.corpus import wordnet
from django.core.paginator import Paginator

nltk.download('wordnet')
nltk.download('omw-1.4')

kw_model = KeyBERT()

def home(request):
    #use HttpResponse instead of render to write html code
    dict1=['']
    return render(request, "home.html")

# ✅ Function to get synonyms of keywords

def get_synonyms(word):
    synonyms = set()
    for syn in wordnet.synsets(word):
        for lemma in syn.lemmas():
            synonyms.add(lemma.name())
    return list(synonyms)

# ✅ Function to extract keywords and synonyms from query
def extract_keywords(query):
    keywords = kw_model.extract_keywords(query, keyphrase_ngram_range=(1, 2), top_n=5)
    keywords = [kw[0] for kw in keywords]

    all_keywords = set(keywords)

    for word in keywords:
        print(word)
        all_keywords.update(get_synonyms(word))  # Add synonyms
    print(all_keywords)

    return list(all_keywords)

# ✅ Function to search in CSV
def print_csv_file(csv_file, query,page=1):
    search_terms = extract_keywords(query)  # Get keywords & synonyms
    results = []

    with open(csv_file, mode='r', encoding='utf-8') as file:
        reader = csv.DictReader(file)

        ''''''for row in reader:
            text = f"{row.get('Description', '')} {row.get('Offense', '')}".lower()

            if any(term.lower() in text for term in search_terms):
                results.append({
                    "Section": row.get("Section", "N/A"),
                    "Offense": row.get("Offense", "N/A"),
                    "Punishment": row.get("Punishment", "N/A"),
                    "Description": row.get("Summary", "N/A").strip()
                })''''''
        for row in reader:
            text = f"{row.get('Description', '')} {row.get('Offense', '')}".lower()

            # Find which keywords matched
            matched_terms = [term for term in search_terms if term.lower() in text]

            if matched_terms:  # ✅ Only add rows that matched
                results.append({
                    "Section": row.get("Section", "N/A"),
                    "Offense": row.get("Offense", "N/A"),
                    "Punishment": row.get("Punishment", "N/A"),
                    "Description": row.get("Summary", "N/A").strip(),
                    "Matched_Keywords": ", ".join(matched_terms)  # ✅ Store matched keywords
                })
    paginator = Paginator(results, 8)
    page_obj = paginator.get_page(page)

    return page_obj
#TODO: GET THE VERB OUT OF CONTEXT AND THEN SEARCH

# ✅ Django Search View
def search(request):
    query = str(request.GET.get('query', ''))
    page= request.GET.get('page', 1)
    results = print_csv_file("C:\\Users\\rosha\\projects\\CODILATERAL\\hackathon\\ipc_sections_summarized.csv", query,page)

    return render(request, "query.html", {'results': results, 'query': query})
'''

'''
import csv
#import nltk
from django.shortcuts import render
#from keybert import KeyBERT
#from nltk.corpus import wordnet
from django.core.paginator import Paginator



def home(request):
    dict1=['']
    return render(request, "home.html")
'''

'''def get_synonyms(word):
    synonyms = wordnet.synsets(word)
    for syn in wordnet.synsets(word):
        for lemma in syn.lemmas():
            synonyms.add(lemma.name())
    return list(synonyms)'''

'''def extract_keywords(query):
    keywords = kw_model.extract_keywords(query, keyphrase_ngram_range=(1, 2), top_n=5)
    keywords = [kw[0] for kw in keywords]

    all_keywords = set(keywords)

    for word in keywords:
        print(word)
        all_keywords.update(get_synonyms(word))  # Add synonyms
    print(all_keywords)

    return list(all_keywords)'''

# ✅ Function to search in CSV
'''def print_csv_file(csv_file, query,page=1):
    search_terms=query
    #search_terms = extract_keywords(query)
    results = []

    with open(csv_file, mode='r', encoding='utf-8') as file:
        reader = csv.DictReader(file)
        for row in reader:
            text = f"{row.get('Description', '')} {row.get('Offense', '')}".lower()

            # Find which keywords matched
            matched_terms = [term for term in search_terms if term.lower() in text]

            if matched_terms:
                results.append({
                    "Section": row.get("Section", "N/A"),
                    "Offense": row.get("Offense", "N/A"),
                    "Punishment": row.get("Punishment", "N/A"),
                    "Description": row.get("Summary", "N/A").strip(),
                    "Matched_Keywords": ", ".join(matched_terms)
                })
    paginator = Paginator(results, 8)
    page_obj = paginator.get_page(page)

    return page_obj
#TODO: GET THE VERB OUT OF CONTEXT AND THEN SEARCH

# ✅ Django Search View
def search(request):
    query = str(request.GET.get('query', ''))
    page= request.GET.get('page', 1)
    results = print_csv_file("C:\\Users\\rosha\\projects\\roshan\\hackathon\\ipc_sections_summarized.csv", query,page)

    return render(request, "query.html", {'results': results, 'query': query})
'''
'''
import csv
from django.shortcuts import render
from django.http import HttpResponse

def home(request):
    #use HttpResponse instead of render to write html code
    dict1=['']
    return render(request,"home.html")

def search(request):
    query = str(request.GET.get('query', ''))
    results = print_csv_file("C:\\Users\\rosha\\projects\\roshan\\hackathon\\ipc_sections_summarized.csv", query)

    return render(request, "query.html", {'results': results,'query':query}) 

def print_csv_file(csv_file, query):
    results = [] 

    with open(csv_file, mode='r', encoding='utf-8') as file:
        reader = csv.DictReader(file) 

        for row in reader:
            if 'Description' in row and (query.lower() in row['Description'].lower() or query.lower() in row['Offense'].lower()):
                results.append({
                    "Section": row.get("Section", "N/A"), 
                    "Offense": row.get("Offense", "N/A") if not row.get("Offense")=='nan' else 'NA',
                    "Punishment": row.get("Punishment", "N/A") if not row.get("Punishment")=='nan' else 'NA',
                    "Description": row.get("Summary", "N/A").strip()
                })
    print(results)
    return results'''

"""

#TODO: GET THE VERB OUT OF CONTEXT AND THEN SEARCH

import csv
import nltk
from django.shortcuts import render
from jedi import Project
from keybert import KeyBERT
from nltk.corpus import wordnet
from django.core.paginator import Paginator

nltk.download('wordnet')
nltk.download('omw-1.4')
kw_model = KeyBERT()

def home(request):
    return render(request,'home.html')

def count_words(text):
    return len(text.split())


def get_synonyms(word):
    synonyms = set()
    for syn in wordnet.synsets(word):
        for lemma in syn.lemmas():
            synonyms.add(lemma.name())
    return list(synonyms)

def extract_keywords(query):
    keywords = kw_model.extract_keywords(query, keyphrase_ngram_range=(1, 2), top_n=5)
    keywords = [kw[0] for kw in keywords]

    all_keywords = set(keywords)

    for word in keywords:
        print(word)
        all_keywords.update(get_synonyms(word))
    print(all_keywords)

    return list(all_keywords)

def print_csv_file(csv_file, query,page=1):
    search_terms = []  # Initialize as an empty list


    if (count_words(query)) == 1:  # Check if the query has only one word
        search_terms.append(query.lower())  # If one word, just add that word (lowercase)
    else:
        search_terms = extract_keywords(query)  # Otherwise, extract keywords and synonyms


    results = []


    with open(csv_file, mode='r', encoding='utf-8') as file:
        reader = csv.DictReader(file)
        for row in reader:
            text = f"{row.get('Description', '')} {row.get('Offense', '')}".lower()
            matched_terms = [term for term in search_terms if term.lower() in text]

            if matched_terms:
                results.append({
                    "Section": row.get("Section", "N/A")if not row.get("Section")=='nan' else 'NA',
                    "Offense": row.get("Offense", "N/A") if not row.get("Offense")=='nan' else 'NA',
                    "Punishment": row.get("Punishment", "N/A") if not row.get("Punishment")=='nan' else 'NA',
                    "Description": row.get("Summary", "N/A").strip() if not row.get("Summary")=='nan' else 'NA',
                    "Matched_Keywords": ", ".join(matched_terms)
                })
    paginator = Paginator(results, 8)
    page_obj = paginator.get_page(page)

    return page_obj

def search(request):
    query = str(request.GET.get('query', ''))
    page= request.GET.get('page', 1)
    results = print_csv_file("C:\\Users\\rosha\\projects\\roshan\\hackathon\\ipc_sections_summarized.csv", query,page)

    return render(request, "query.html", {'results': results, 'query': query})
"""

#TODO: GET THE VERB OUT OF CONTEXT AND THEN SEARCH

'''import csv
import nltk
from django.shortcuts import render
from jedi import Project
from keybert import KeyBERT
from nltk.corpus import wordnet
from django.core.paginator import Paginator

nltk.download('wordnet')
nltk.download('omw-1.4')
kw_model = KeyBERT()

def home(request):
    return render(request,'home.html')

def count_words(text):
    return len(text.split())


def get_synonyms(word):
    synonyms = set()
    for syn in wordnet.synsets(word):
        for lemma in syn.lemmas():
            synonyms.add(lemma.name())
    return list(synonyms)

def extract_keywords(query):
    keywords = kw_model.extract_keywords(query, keyphrase_ngram_range=(1, 2), top_n=5)
    keywords = [kw[0] for kw in keywords]

    all_keywords = set(keywords)

    for word in keywords:
        print(word)
        all_keywords.update(get_synonyms(word))
    print(all_keywords)

    return list(all_keywords)

def print_csv_file(csv_file, query,page=1):
    search_terms = []  # Initialize as an empty list


    if (count_words(query)) == 1:  # Check if the query has only one word
        search_terms.append(query.lower())  # If one word, just add that word (lowercase)
    else:
        search_terms = extract_keywords(query)  # Otherwise, extract keywords and synonyms


    results = []


    with open(csv_file, mode='r', encoding='utf-8') as file:
        reader = csv.DictReader(file)
        for row in reader:
            text = f"{row.get('Description', '')} {row.get('Offense', '')}".lower()
            matched_terms = [term for term in search_terms if term.lower() in text]

            if matched_terms:
                results.append({
                    "Section": row.get("Section", "N/A")if not row.get("Section")=='nan' else 'NA',
                    "Offense": row.get("Offense", "N/A") if not row.get("Offense")=='nan' else 'NA',
                    "Punishment": row.get("Punishment", "N/A") if not row.get("Punishment")=='nan' else 'NA',
                    "Description": row.get("Summary", "N/A").strip() if not row.get("Summary")=='nan' else 'NA',
                    "Matched_Keywords": ", ".join(matched_terms)
                })
    paginator = Paginator(results, 8)
    page_obj = paginator.get_page(page)

    return page_obj

def search(request):
    query = str(request.GET.get('query', ''))
    page= request.GET.get('page', 1)
    results = print_csv_file("C:\\Users\\rosha\\projects\\roshan\\hackathon\\ipc_sections_summarized.csv", query,page)

    return render(request, "query.html", {'results': results, 'query': query})
'''
import csv
import nltk
from django.shortcuts import render,redirect
from keybert import KeyBERT
from nltk.corpus import wordnet
from django.core.paginator import Paginator

nltk.download('wordnet')
nltk.download('omw-1.4')
kw_model = KeyBERT()

# List of CSV files
CSV_FILES = [
    "C:\\Users\\rosha\\projects\\CODILATERAL\\hackathon\\cpc_sections_summarized.csv",
    "C:\\Users\\rosha\\projects\\CODILATERAL\\hackathon\\crps_summary.csv",
    "C:\\Users\\rosha\\projects\\CODILATERAL\\hackathon\\ipc_sections_summarized.csv",
    "C:\\Users\\rosha\\projects\\CODILATERAL\\hackathon\\ida_summary.csv",
    "C:\\Users\\rosha\\projects\\CODILATERAL\\hackathon\\iea_summary.csv",
    "C:\\Users\\rosha\\projects\\CODILATERAL\\hackathon\\mva_summary.csv",
    "C:\\Users\\rosha\\projects\\CODILATERAL\\hackathon\\cpc_sections_summarized.csv"
]

def home(request):
    dark_mode = request.session.get("dark_mode", False)
    return render(request, 'home.html',{'dark_mode': dark_mode})

def toggle_dark_mode(request):
    request.session["dark_mode"] = not request.session.get("dark_mode", False)
    return redirect("home")


def count_words(text):
    return len(text.split())

def get_synonyms(word):
    synonyms = set()
    for syn in wordnet.synsets(word):
        for lemma in syn.lemmas():
            synonyms.add(lemma.name())
    return list(synonyms)

def extract_keywords(query):
    keywords = kw_model.extract_keywords(query, keyphrase_ngram_range=(1, 2), top_n=5)
    keywords = [kw[0] for kw in keywords]
    all_keywords = set(keywords)
    for word in keywords:
        all_keywords.update(get_synonyms(word))
    return list(all_keywords)

def print_csv_files(csv_files, query, page=1):
    search_terms = [query.lower()] if count_words(query) == 1 else extract_keywords(query)
    results = []
    for csv_file in csv_files:
        print("haaahhahahahahahaha")
        with open(csv_file, mode='r', encoding='utf-8') as file:
            reader = csv.DictReader(file)
            for row in reader:
                #print(row.get('Summary', 'N/A'))
                text = f"{row.get('Description', '')} {row.get('Summary', '')} {row.get('Offense', '')} {row.get('Title','')}".lower()
                matched_terms = [term for term in search_terms if term.lower() in text]
                if matched_terms:
                    results.append({
                        "Section": row.get("Section", "N/A") if row.get("Section") != 'nan' else 'NA',
                        "Offense": row.get("Offense", "N/A") if row.get("Offense") != 'nan' else 'NA',
                        "Punishment": row.get("Punishment", "N/A") if row.get("Punishment") != 'nan' else 'NA',
                        "Description": row.get("Summary", "N/A").strip() if row.get("Summary") != 'nan' else 'NA',
                        "Matched_Keywords": ", ".join(matched_terms)
                    })

    paginator = Paginator(results, 5)
    return paginator.get_page(page)

def search(request):
    query = str(request.GET.get('query', ''))
    page = request.GET.get('page', 1)
    results = print_csv_files(CSV_FILES, query, page)
    return render(request, "query.html", {'results': results, 'query': query})

def trends(request):
    print("hahhahaah")

def about(request):
    return render(request, "about2.html")
