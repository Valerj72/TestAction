from django.shortcuts import render, redirect
from django.contrib import messages

word_list = []

def words(request):
    if request.method == "POST":
        if 'file' in request.FILES:
            file = request.FILES.get('file')
            text = file.read().decode('utf-8', errors='ignore')
            word_list.clear()
            for word in text.lower().split():
                if word.isalpha():
                    word_list.append(word)
            messages.success(request, f'Было добавлено {len(word_list)} слов из файла!')
            return redirect('words')
        if 'word' in request.POST:
            word = request.POST.get('word', '').strip().lower()
            count_word = word_list.count(word)
            if word:
                messages.success(request, f'Слово {word} встречается {count_word} раз!')
            else:
                messages.warning(request, f'Введите слово для подсчёта!')
            return redirect('words')
    return render(request, 'words.html', {'words': ', '.join(word_list)})


