from django.db import migrations


def seed(apps, schema_editor):
    apps.get_model("main", "SiteSettings").objects.create()
    Contact = apps.get_model("main", "Contact")
    rows = [
        ("facebook", "Drx Dara Clayhrt Dnz", "", "https://www.facebook.com/Drx.Dara.PcRent.n.Pilot/"),
        ("discord", "Dara ClayHrt", "daraclayhrt", "https://discord.com/users/1515557923609116762"),
        ("discord", "Hellno or Yes? 🖤 DRX - Berry.", "hellno_0", "https://discord.com/users/1538586718599389375"),
        ("discord", "Zoro", "zoro.ry", "https://discord.com/users/1506622428846227506"),
    ]
    for n, (platform, name, username, link) in enumerate(rows, 1):
        Contact.objects.create(platform=platform, name=name, username=username, link=link, order=n)


class Migration(migrations.Migration):
    dependencies = [("main", "0001_initial")]
    operations = [migrations.RunPython(seed, migrations.RunPython.noop)]
