from .models import *
from rest_framework.views import APIView
from django.db.models.functions import ExtractYear, RowNumber
from django.db.models import Count, Window, F
from rest_framework.response import Response
from .serializer import ApiSerializer
class GetApi(APIView):
    def get(self, requests):
        top_languages = (
            LanguagesSize.objects
            .annotate(year=ExtractYear('repo__createdAt'))
            .values('year', 'language__name')
            .annotate(repo_count=Count('repo_id'))
            .annotate(
                rn=Window(
                    expression=RowNumber(),
                    partition_by=[F('year')],
                    order_by=F('repo_count').desc()
                )
            )
            .filter(rn__lte=5)
            .order_by('year', '-repo_count')
        )
        # language = LanguagesSize.objects.raw(
        #     """WITH years AS (
        #             SELECT EXTRACT(YEAR FROM "createdAt") AS year, id AS repo_id
        #             FROM task1_repository
        #         ),
        #         languages AS (
        #             SELECT
        #                 y.year,
        #                 l.language_id,
        #                 COUNT(l.repo_id) AS repo_count
        #             FROM task1_languagessize l
        #             LEFT JOIN years y ON y.repo_id = l.repo_id
        #             GROUP BY y.year, l.language_id
        #         ),
        #         ranked AS (
        #             SELECT
        #                 year,
        #                 language_id,
        #                 repo_count,
        #                 ROW_NUMBER() OVER (PARTITION BY year ORDER BY repo_count DESC) AS rn
        #             FROM languages
        #         )
        #         SELECT
        #             year,
        #             l1.name,
        #             repo_count
        #         FROM ranked
        #         left join task1_language l1 on l1.id = ranked.language_id
        #         WHERE rn <= 5
        #         ORDER BY year, repo_count DESC;
        #         """
        # )
        serializer = ApiSerializer(top_languages, many = True)
        return Response(serializer.data)

