# This is a test method to insert in Django's existing expressions.tests.ExistsTests.
def test_negated_empty_exists_inside_case(self):
    manager = Manager.objects.create()
    free = ~Exists(Manager.objects.none())
    status = Case(
        When(free, then=Value("free")),
        default=Value("busy"),
        output_field=CharField(),
    )
    row = Manager.objects.annotate(free=free, status=status).get(pk=manager.pk)
    self.assertIs(row.free, True)
    self.assertEqual(row.status, "free")
