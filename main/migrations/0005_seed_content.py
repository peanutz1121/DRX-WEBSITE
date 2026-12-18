from django.db import migrations


def seed(apps, schema_editor):
    """Move the text that used to be hard-coded in the template into the database."""
    PCRate, PilotPlan, Step, WhyPoint = (apps.get_model("main", n) for n in ("PCRate", "PilotPlan", "Step", "WhyPoint"))
    if not PCRate.objects.exists():
        for n, t in enumerate(["10 php / hour", "30 php / 5 hrs", "40 php / 8 hrs", "60 php / 12 hrs"], 1):
            PCRate.objects.create(text=t, order=n)
    if not PilotPlan.objects.exists():
        rows = [
            ("#Yours - 1", "", "(( Have slot rooms ))", "2nd/3rd: ₱5/hour", False),
            ("#Yours-2", "(A.M)", "(( Our room, 10:00pm-11:00am ))\n(( 5 minimum hrs )) (( Mon - Sun ))", "1st: ₱10/hour,\n2nd/3rd: ₱10/hour", False),
            ("#Yours-3", "(P.M)", "(( Our room, 11:00am–11:00pm ))", "1st: ₱10/hour,\n2nd/3rd: ₱10/hour", False),
            ("#Yours-4", "(P.M, Special Hrs)", '(( 11:00am-7:00pm ))\n(( "Your Dev + Mine" ))',
             "1st: ₱10/hour,\n2nd/3rd: ₱5/hour.\nPAG SINIPAG ,D! BUSY 😂", True),
        ]
        for n, (title, tag, details, prices, special) in enumerate(rows, 1):
            PilotPlan.objects.create(title=title, tag=tag, details=details, prices=prices, special=special, order=n)
    if not Step.objects.exists():
        for n, (e, t) in enumerate([("💬", "DM Us"), ("🕒", "Choose Your Time"), ("💳", "Make a Payment"), ("🎮", "Happy Playing")], 1):
            Step.objects.create(emoji=e, text=t, order=n)
    if not WhyPoint.objects.exists():
        for n, t in enumerate(["Legit Pilots and Rents since January 2026.", "Affordable Rates", "Friendly Pilots", "Rebates for non bt PC-Rents."], 1):
            WhyPoint.objects.create(text=t, order=n)


class Migration(migrations.Migration):
    dependencies = [("main", "0004_content")]
    operations = [migrations.RunPython(seed, migrations.RunPython.noop)]
