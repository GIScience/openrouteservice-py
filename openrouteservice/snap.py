# -*- coding: utf-8 -*-
"""Perform requests to the ORS Snapping API."""

from openrouteservice.utils import _DEFAULT_ORS_API_PATH


def snap(
    client,
    locations,
    profile="driving-car",
    radius=350,
    format="json",
    id=None,
    dry_run=None,
    ors_path=_DEFAULT_ORS_API_PATH,
):
    """Snap each location to the nearest edge of the chosen routing network.

    In JSON, the ``locations`` list retains input order and contains ``None``
    for points outside the search radius. GeoJSON omits unmatched points.
    Each feature's ``properties.source_id`` is the zero-based input index.

    :param locations: Longitude, latitude pairs to snap.
    :type locations: list or tuple
    :param profile: Routing profile, for example ``foot-walking``.
    :type profile: str
    :param radius: Maximum search distance in metres. Defaults to 350.
    :type radius: float
    :param format: Response format, ``json`` or ``geojson``.
    :type format: str
    :param id: Optional identifier returned in the query metadata.
    :type id: str
    :param dry_run: Print the request without sending it.
    :type dry_run: bool
    :param ors_path: Path prefix for the ORS API without a trailing slash.
    :type ors_path: str
    :returns: The parsed response, or ``None`` for a dry run.
    :rtype: dict or None
    """
    params = {"locations": locations, "radius": radius}
    if id is not None:
        params["id"] = id

    return client.request(
        f"{ors_path}/v2/snap/{profile}/{format}",
        {},
        post_json=params,
        dry_run=dry_run,
    )
