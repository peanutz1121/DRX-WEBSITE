import mimetypes

from django.conf import settings
from django.core.files.base import ContentFile
from django.core.files.storage import Storage
from django.utils.deconstruct import deconstructible


@deconstructible
class DatabaseStorage(Storage):
    """Keeps uploaded files in the database, because Vercel cannot keep files on disk."""

    def _save(self, name, content):
        from .models import StoredFile
        content.seek(0)
        StoredFile.objects.update_or_create(name=name, defaults={
            "content_type": mimetypes.guess_type(name)[0] or "application/octet-stream",
            "data": content.read()})
        return name

    def _open(self, name, mode="rb"):
        from .models import StoredFile
        return ContentFile(bytes(StoredFile.objects.get(name=name).data), name=name)

    def exists(self, name):
        from .models import StoredFile
        return StoredFile.objects.filter(name=name).exists()

    def delete(self, name):
        from .models import StoredFile
        StoredFile.objects.filter(name=name).delete()

    def size(self, name):
        return len(self._open(name).read())

    def url(self, name):
        return settings.MEDIA_URL + name
