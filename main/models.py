from django.core.validators import FileExtensionValidator
from django.db import models


class SiteSettings(models.Model):
    # branding
    short_name = models.CharField("Big title / logo", max_length=20, default="DRX")
    brand_name = models.CharField(max_length=80, default="Dara ClayHrt Dnz")
    badge = models.CharField(max_length=60, default="PILOT & PC RENTS")
    tagline = models.CharField(max_length=80, default="Play • Grind • Enjoy")
    icon = models.FileField(
        "Site icon (favicon)", upload_to="site/", blank=True,
        validators=[FileExtensionValidator(["png", "ico", "svg", "jpg", "jpeg", "webp"])])
    page_title = models.CharField(max_length=120, default="DRX – Dara ClayHrt Dnz | Pilot & PC Rents")
    meta_description = models.CharField(
        max_length=200, default="DRX by Dara ClayHrt Dnz: friendly game pilots and affordable PC rents. Play, grind, enjoy.")
    # hero buttons
    cta_primary = models.CharField("Hero button 1", max_length=30, default="DM Us")
    cta_secondary = models.CharField("Hero button 2", max_length=30, default="View Rates")
    # section titles
    rent_title = models.CharField("PC Rent title", max_length=60, default="DRX PC Rent")
    sale_main = models.CharField("Sale line (leave empty to hide)", max_length=80, blank=True, default="★ 100 php / 24 hrs ★")
    sale_tag = models.CharField("Sale banner (leave empty to hide)", max_length=80, blank=True, default="★ X-MAS SALE ★")
    pilot_title = models.CharField("Pilot Rates title", max_length=60, default="#DRX Pilot Rates")
    pilot_subtitle = models.CharField("Pilot Rates subtitle", max_length=80, blank=True, default="Our Dev / or Yours")
    inquire_title = models.CharField("How to Inquire title", max_length=60, default="How to Inquire ♡")
    why_title = models.CharField("Why Us title", max_length=60, default="Why Choose Us?")
    contact_title = models.CharField("Contact title", max_length=60, default="♛ Contact Us ♡")
    footer_note = models.CharField(max_length=80, default="All rights reserved.")

    class Meta:
        verbose_name_plural = "Site settings"

    def __str__(self):
        return "Website text"

    @property
    def rent_head(self):
        return self.rent_title.rpartition(" ")[0]

    @property
    def rent_last(self):
        return self.rent_title.rpartition(" ")[2]


class PCRate(models.Model):
    text = models.CharField("Rate", max_length=60, help_text="e.g. 10 php / hour")
    order = models.PositiveIntegerField(default=0)
    active = models.BooleanField(default=True)

    class Meta:
        ordering = ["order", "id"]
        verbose_name = "PC rate"

    def __str__(self):
        return self.text


class PilotPlan(models.Model):
    title = models.CharField(max_length=60)
    tag = models.CharField("Small tag", max_length=60, blank=True, help_text="e.g. (A.M)")
    details = models.TextField(blank=True, help_text="One line per row")
    prices = models.TextField(blank=True, help_text="One price per line")
    special = models.BooleanField("Highlight (red)", default=False)
    order = models.PositiveIntegerField(default=0)
    active = models.BooleanField(default=True)

    class Meta:
        ordering = ["order", "id"]

    def __str__(self):
        return self.title

    @property
    def detail_lines(self):
        return [l.strip() for l in self.details.splitlines() if l.strip()]

    @property
    def price_lines(self):
        return [l.strip() for l in self.prices.splitlines() if l.strip()]


class Step(models.Model):
    emoji = models.CharField(max_length=8, default="💬")
    text = models.CharField(max_length=60)
    order = models.PositiveIntegerField(default=0)
    active = models.BooleanField(default=True)

    class Meta:
        ordering = ["order", "id"]

    def __str__(self):
        return self.text


class WhyPoint(models.Model):
    text = models.CharField(max_length=120)
    order = models.PositiveIntegerField(default=0)
    active = models.BooleanField(default=True)

    class Meta:
        ordering = ["order", "id"]

    def __str__(self):
        return self.text


class Song(models.Model):
    title = models.CharField(max_length=100)
    artist = models.CharField(max_length=100, blank=True)
    file = models.FileField(
        "Audio file", upload_to="songs/", blank=True,
        validators=[FileExtensionValidator(["mp3", "ogg", "wav", "m4a", "aac", "webm", "opus"])],
        help_text="Up to 4 MB. For bigger songs paste a direct link below instead.")
    url = models.URLField("or direct audio link", blank=True, help_text="e.g. https://.../song.mp3")
    order = models.PositiveIntegerField(default=0)
    active = models.BooleanField(default=True)

    class Meta:
        ordering = ["order", "id"]

    def __str__(self):
        return self.title

    def clean(self):
        from django.core.exceptions import ValidationError
        if not self.file and not self.url:
            raise ValidationError("Upload an audio file or paste an audio link.")

    @property
    def src(self):
        return self.file.url if self.file else self.url


class Contact(models.Model):
    platform = models.CharField(max_length=10, choices=[("facebook", "Facebook"), ("discord", "Discord")])
    name = models.CharField(max_length=100)
    username = models.CharField(max_length=60, blank=True)
    link = models.URLField()
    photo = models.ImageField(upload_to="profiles/", blank=True)
    order = models.PositiveIntegerField(default=0)
    active = models.BooleanField(default=True)

    class Meta:
        ordering = ["order", "id"]

    def __str__(self):
        return f"{self.get_platform_display()}: {self.name}"


class StoredFile(models.Model):
    name = models.CharField(max_length=255, unique=True)
    content_type = models.CharField(max_length=100)
    data = models.BinaryField()

    def __str__(self):
        return self.name
