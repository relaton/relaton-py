from unittest import TestCase

from relaton.models import BibliographicItem, Place, PlaceRegion


class PlaceTestCase(TestCase):
    """relaton/relaton-py#66: ``place`` is the structured model, not a string."""

    def bibitem(self, **kwargs):
        return BibliographicItem(docid=[{"id": "ISO 9001", "type": "ISO"}], **kwargs)

    def test_item_place_is_structured(self):
        item = self.bibitem(place=[
            {
                "city": "Geneva",
                "region": [{"iso": "CH-GE", "recommended": True}],
                "country": [{"iso": "CH", "content": "Switzerland"}],
                "formatted_place": "Geneva, Switzerland",
            },
            "bib place",
        ])

        place = item.place[0]
        self.assertIsInstance(place, Place)
        self.assertEqual(place.city, "Geneva")
        self.assertIsInstance(place.region[0], PlaceRegion)
        self.assertEqual(place.region[0].iso, "CH-GE")
        self.assertTrue(place.region[0].recommended)
        self.assertEqual(place.country[0].content, "Switzerland")
        self.assertEqual(place.formatted_place, "Geneva, Switzerland")
        self.assertEqual(item.place[1], "bib place")

    def test_item_place_accepts_a_plain_string(self):
        item = self.bibitem(place="Monaco")

        self.assertEqual(item.place, "Monaco")

    def test_place_region_accepts_the_legacy_name_spelling(self):
        region = PlaceRegion(name="Region")

        self.assertEqual(region.name, "Region")

    def test_series_place_is_structured(self):
        item = self.bibitem(series=[
            {"title": {"content": "ISO 123"}, "place": {"city": "New York"}},
        ])

        self.assertEqual(item.series[0].place.city, "New York")
