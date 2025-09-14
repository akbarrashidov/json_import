import ijson
from django.core.management.base import BaseCommand
from task1.models import UserGit, Repository, Language, Topic, LanguagesSize, TopicsStars

BATCH_SIZE = 5000


class Command(BaseCommand):
    help = "JSON fayldan maʼlumotlarni import qilish"

    def add_arguments(self, parser):
        parser.add_argument("json_path", type=str, help="JSON fayl manzili")

    def handle(self, *args, **opts):
        path = opts["json_path"]

        with open(path, "r", encoding="utf-8") as f:
            repos = []

            for record in ijson.items(f, "item"):
                owner, _ = UserGit.objects.get_or_create(username=record.get("owner"))
                primary_lang, _ = Language.objects.get_or_create(
                    name=record.get("primaryLanguage")
                )
                repo = Repository(
                    owner=owner,
                    name=record.get("name"),
                    stars=record.get("stars"),
                    forks=record.get("forks"),
                    watchers=record.get("watchers"),
                    isFork=record.get("isFork"),
                    isArchived=record.get("isArchived"),
                    languagesCount=record.get("languagesCount"),
                    topicCount=record.get("topicCount"),
                    diskUsageKb=record.get("diskUsageKb"),
                    pullRequests=record.get("pullRequests"),
                    issues=record.get("issues"),
                    description=record.get("description"),
                    primaryLanguage=primary_lang,
                    createdAt=record.get("createdAt"),
                    pushedAt=record.get("pushedAt"),
                    defaultBranchCommitCount=record.get("defaultBranchCommitCount"),
                    license=record.get("license"),
                    assignableUserCount=record.get("assignableUserCount"),
                    codeOfConduct=record.get("codeOfConduct"),
                    forkingAllowed=record.get("forkingAllowed"),
                    nameWithOwner=record.get("nameWithOwner"),
                    parent=record.get("parent"),
                )
                repo.save()

                for lang in record.get("languages", []):
                    lang_obj, _ = Language.objects.get_or_create(
                        name=lang.get("name")
                    )
                    LanguagesSize.objects.create(
                        repo=repo,
                        language=lang_obj,
                        size=lang.get("size"),
                    )

                for topic in record.get("topics", []):
                    topic_obj, _ = Topic.objects.get_or_create(name=topic.get("topic"))
                    TopicsStars.objects.create(
                        repo=repo,
                        topic=topic_obj,
                        stars=topic.get("stars"),
                    )

                repos.append(repo)

                if len(repos) >= BATCH_SIZE:
                    self.stdout.write(f"{len(repos)} ta repo import qilindi.")
                    repos.clear()

        self.stdout.write(self.style.SUCCESS("Import tugadi"))
