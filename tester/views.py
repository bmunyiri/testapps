from django.shortcuts import render

# This view just shows the empty search form
def index(request):
    return render(request, 'index.html')

# This view gets the word from the form and displays it
def show_word(request):
    # Get the word from the URL (if it exists, otherwise return an empty string)
    word = request.GET.get('word', 'no words found') 
    return render(request, 'words.html', {'word': word})
