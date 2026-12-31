# -*- coding: utf-8 -*-
"""Check requests and responses for the ORS snapping endpoint."""

import test as _test

import responses
from responses.matchers import json_params_matcher


class SnapTest(_test.TestCase):
    locations = [[8.681495, 49.51461], [8.686507, 49.41943]]

    @responses.activate
    def test_snap_keeps_unmatched_locations(self):
        result = {"locations": [None, {"location": self.locations[1]}]}
        responses.add(
            responses.POST,
            "https://api.heigit.org/openrouteservice/v2/snap/driving-car/json",
            match=[
                json_params_matcher(
                    {"locations": self.locations, "radius": 350}
                )
            ],
            json=result,
        )

        self.assertEqual(self.client.snap(self.locations), result)

    @responses.activate
    def test_snap_geojson(self):
        result = {
            "type": "FeatureCollection",
            "features": [
                {
                    "type": "Feature",
                    "geometry": {
                        "type": "Point",
                        "coordinates": self.locations[1],
                    },
                    "properties": {"source_id": 1},
                }
            ],
        }
        responses.add(
            responses.POST,
            "https://api.heigit.org/ors/v2/snap/foot-walking/geojson",
            match=[
                json_params_matcher(
                    {"locations": self.locations, "radius": 12.5, "id": "stops"}
                )
            ],
            json=result,
        )

        response = self.client.snap(
            self.locations,
            profile="foot-walking",
            format="geojson",
            radius=12.5,
            id="stops",
            ors_path="/ors",
        )
        self.assertEqual(response, result)

    @responses.activate
    def test_snap_dry_run(self):
        self.assertIsNone(self.client.snap(self.locations, dry_run=True))
        self.assertEqual(len(responses.calls), 0)
