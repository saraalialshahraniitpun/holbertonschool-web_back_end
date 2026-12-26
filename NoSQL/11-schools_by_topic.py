#!/usr/bin/env python3
"""Find the schools having a specific topic."""


def schools_by_topic(mongo_collection, topic):
    """Return the list of schools whose topics include topic."""
    return list(mongo_collection.find({"topics": topic}))
