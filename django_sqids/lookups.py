from django.core.exceptions import EmptyResultSet
from django.db.models.lookups import Exact, In

# SqidsField.get_prep_value() returns None for an unknown sqid. Django would
# treat that as NULL and match empty relations, so these lookups match nothing.

UNKNOWN = object()


class SqidsExact(Exact):
    def get_prep_lookup(self):
        if self.rhs is None:
            return None
        value = super().get_prep_lookup()
        return UNKNOWN if value is None else value

    def as_sql(self, compiler, connection):
        if self.rhs is UNKNOWN:
            raise EmptyResultSet
        return super().as_sql(compiler, connection)


class SqidsIn(In):
    def get_prep_lookup(self):
        values = super().get_prep_lookup()
        if self.rhs_is_direct_value():
            values = [value for value in values if value is not None]
        return values
