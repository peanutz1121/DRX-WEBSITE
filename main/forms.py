from django import forms
from django.contrib.auth.forms import PasswordChangeForm
from django.forms import modelformset_factory

from .models import Contact, PCRate, PilotPlan, SiteSettings, Song, Step, WhyPoint

MAX_UPLOAD = 4 * 1024 * 1024  # Vercel rejects request bodies over ~4.5 MB


class FileInput(forms.ClearableFileInput):
    template_name = "dashboard/file_input.html"


class AudioInput(forms.ClearableFileInput):
    template_name = "dashboard/audio_input.html"


class StyledMixin:
    """Size-limit uploads and give every field a clean widget."""

    def __init__(self, *a, **kw):
        super().__init__(*a, **kw)
        for name, f in self.fields.items():
            if isinstance(f.widget, forms.ClearableFileInput):
                f.widget = AudioInput() if name == "file" else FileInput()
            if isinstance(f.widget, forms.Textarea):
                f.widget.attrs["rows"] = 3

    def clean(self):
        data = super().clean()
        for name, f in self.fields.items():
            up = self.files.get(self.add_prefix(name))
            if up and up.size > MAX_UPLOAD:
                self.add_error(name, "File is too big (max 4 MB).")
        return data


class SiteForm(StyledMixin, forms.ModelForm):
    class Meta:
        model = SiteSettings
        fields = "__all__"


def _form(model, fields):
    meta = type("Meta", (), {"model": model, "fields": fields})
    return type(f"{model.__name__}Form", (StyledMixin, forms.ModelForm), {"Meta": meta})


# section key -> (tab label, hint, model, fields)
SECTIONS = {
    "rates": ("PC Rates", "Each row is one line on the PC Rent board.", PCRate, ["text", "order", "active"]),
    "pilots": ("Pilot Rates", "Details and prices: one line per row.", PilotPlan,
               ["title", "tag", "details", "prices", "special", "order", "active"]),
    "steps": ("How to Inquire", "The steps shown in order.", Step, ["emoji", "text", "order", "active"]),
    "why": ("Why Us", "The check-list under Why Choose Us.", WhyPoint, ["text", "order", "active"]),
    "songs": ("Music", "Background songs. The visitor taps the music button to play; songs play in this order.", Song,
              ["title", "artist", "file", "url", "order", "active"]),
    "contacts": ("Contacts", "Accounts and profile pictures.", Contact,
                 ["platform", "name", "username", "link", "photo", "order", "active"]),
}


def formset_for(key, data=None, files=None):
    _, _, model, fields = SECTIONS[key]
    FS = modelformset_factory(model, form=_form(model, fields), extra=1, can_delete=True)
    return FS(data, files, queryset=model.objects.all(), prefix=key)


class PasswordForm(PasswordChangeForm):
    pass
