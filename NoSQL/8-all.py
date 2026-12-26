#!/usr/bin/env python3
"""List all documents of a MongoDB collection."""


def list_all(mongo_collection):
    """Return a list of all documents, empty if there are none."""
    return list(mongo_collection.find())
