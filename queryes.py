import django
import os
import datetime
from django.utils import timezone



os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'project.settings')
django.setup()

if __name__ == "__main__":
    from apps.db_train_alternative.models import Blog, Author, AuthorProfile, Entry, Tag

    obj = Entry.objects.filter(author__name__contains='author')
    print(obj)

    obj = Entry.objects.filter(author__authorprofile__city=None)
    print(obj)

    print(Entry.objects.get(id__exact=4))
    print(Entry.objects.get(id=4))  # Аналогично exact
    print(Blog.objects.get(name__iexact="Путешествия по миру"))
    print(Entry.objects.filter(id__in=[1, 3, 4]))
    print(Entry.objects.filter(number_of_comments__in='123'))

    start_date = timezone.make_aware(datetime.datetime(2023, 1, 1))
    end_date = timezone.make_aware(datetime.datetime(2023, 12, 31))
    print(Entry.objects.filter(pub_date__range=(start_date, end_date)))
    print(Entry.objects.filter(pub_date__date__gt=datetime.date(2024, 1, 1)))
    print(Entry.objects.filter(pub_date__time=datetime.time(12, 00)))
    print(Entry.objects.filter(pub_date__time__range=(datetime.time(6), datetime.time(17))))
    print(AuthorProfile.objects.filter(city__isnull=True))
    print(Blog.objects.count())  # Можно ко всей таблице
    print(Blog.objects.filter(id__gte=2).count())  # Можно к запросу

    all_data = Blog.objects.all()
    filtred_data = all_data.filter(id__gte=2)
    print(filtred_data.count())  # Можно к частным запросам








