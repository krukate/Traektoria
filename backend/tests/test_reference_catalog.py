import pytest
from apps.competencies.models import Competency
from apps.competencies.serializers import CompetencySerializer

@pytest.mark.django_db
def test_reference_catalog_is_available():
    rows = Competency.objects.filter(code__startswith='REF-')
    assert rows.count() == 30
    assert rows.filter(type='professional').count() == 21
    assert rows.filter(type='personal').count() == 9
    for row in rows:
        assert row.description and row.source_title and row.source_url.startswith('https://')
        item = CompetencySerializer(row).data
        assert item['source_url'] == row.source_url

@pytest.mark.django_db
def test_manual_competency_has_no_claimed_source():
    serializer = CompetencySerializer(data={'code':'CUSTOM-TEST','name':'Внутренний навык','type':'professional','description':'Описание','source_url':'https://example.com'})
    assert serializer.is_valid(), serializer.errors
    row = serializer.save()
    assert row.source_url == ''
