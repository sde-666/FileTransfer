from django.shortcuts import render, get_object_or_404
from .forms import FileShareForm
from .models import FileShare
from django.http import FileResponse

def file_transfer(request):
    code = None

    if request.method == 'POST':
        if 'upload' in request.POST:
            form = FileShareForm(request.POST, request.FILES)
            if form.is_valid():
                instance = form.save()
                code = instance.code
        elif 'download' in request.POST:
            code = request.POST.get('download_code')
            file_obj = get_object_or_404(FileShare, code=code)
            return FileResponse(file_obj.file, as_attachment=True)

    else:
        form = FileShareForm()

    return render(request, 'transfer/transfer.html', {'form': form, 'code': code})
