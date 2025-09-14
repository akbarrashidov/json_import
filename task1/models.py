from django.db import models


class UserGit(models.Model):
    username = models.CharField(unique=True, max_length=100)

    def __str__(self):
        return self.username


class Language(models.Model):
    name = models.CharField(max_length=500, null=True, blank=True)

    def __str__(self):
        return self.name or "—"


class Topic(models.Model):
    name = models.CharField(max_length=500, null=True, blank=True)

    def __str__(self):
        return self.name or "—"


class Repository(models.Model):
    owner = models.ForeignKey("UserGit", on_delete=models.CASCADE, null=True, blank=True)
    name = models.CharField(max_length=500, null=True, blank=True)
    stars = models.BigIntegerField(null=True, blank=True)
    forks = models.BigIntegerField(null=True, blank=True)
    watchers = models.BigIntegerField(null=True, blank=True)
    isFork = models.BooleanField(default=False)
    isArchived = models.BooleanField(default=False)
    languagesCount = models.IntegerField(null=True, blank=True)
    topicCount = models.IntegerField(null=True, blank=True)
    diskUsageKb = models.CharField(max_length=500, null=True, blank=True)
    pullRequests = models.BigIntegerField(null=True, blank=True)
    issues = models.BigIntegerField(null=True, blank=True)
    description = models.TextField(null=True, blank=True)
    primaryLanguage = models.ForeignKey(
        "Language", on_delete=models.RESTRICT, null=True, blank=True
    )
    createdAt = models.DateTimeField(null=True, blank=True)
    pushedAt = models.DateTimeField(null=True, blank=True)
    defaultBranchCommitCount = models.IntegerField(null=True, blank=True)
    license = models.TextField(null=True, blank=True)
    assignableUserCount = models.IntegerField(null=True, blank=True)
    codeOfConduct = models.TextField(null=True, blank=True)
    forkingAllowed = models.BooleanField(default=False)
    nameWithOwner = models.CharField(max_length=500, null=True, blank=True)
    parent = models.CharField(max_length=500, null=True, blank=True)

    def __str__(self):
        return self.name or "—"


class LanguagesSize(models.Model):
    repo = models.ForeignKey("Repository", on_delete=models.CASCADE, null=True, blank=True)
    language = models.ForeignKey("Language", on_delete=models.CASCADE, null=True, blank=True)
    size = models.BigIntegerField(null=True, blank=True)

    def __str__(self):
        return f"{self.language} ({self.size})"


class TopicsStars(models.Model):
    repo = models.ForeignKey("Repository", on_delete=models.CASCADE, null=True, blank=True)
    topic = models.ForeignKey("Topic", on_delete=models.CASCADE, null=True, blank=True)
    stars = models.BigIntegerField(null=True, blank=True)

    def __str__(self):
        return f"{self.topic} | {self.stars}"
