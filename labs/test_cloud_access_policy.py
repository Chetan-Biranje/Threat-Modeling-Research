"""Synthetic cloud access and tenant isolation policy, not a cloud provider emulator."""
import unittest


def permits(request, grants):
    keys = ("principal", "tenant", "resource", "action")
    if any(not isinstance(request.get(k), str) or not request[k] for k in keys):
        return False
    return any(all(g.get(k) == request[k] for k in keys) and g.get("enabled") is True for g in grants)

class CloudAccessTests(unittest.TestCase):
    def setUp(self):
        self.req = {"principal": "demo-user", "tenant": "A", "resource": "bucket-demo", "action": "read"}
        self.grant = dict(self.req, enabled=True)
    def test_exact(self):
        self.assertTrue(permits(self.req, [self.grant]))
    def test_cross_tenant(self):
        self.assertFalse(permits(dict(self.req, tenant="B"), [self.grant]))
    def test_no_grants(self):
        self.assertFalse(permits(self.req, []))
    def test_disabled(self):
        self.assertFalse(permits(self.req, [dict(self.grant, enabled=False)]))
