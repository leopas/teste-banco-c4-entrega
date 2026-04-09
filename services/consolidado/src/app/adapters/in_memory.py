from __future__ import annotations

from app.domain.models import ConsolidadoMetricas


class InMemoryConsolidadoRepository:
    def __init__(self) -> None:
        self._items = {}

    def get(self, business_date, filial_id):
        return self._items.get((business_date.isoformat(), filial_id))

    def upsert(self, consolidado) -> None:
        self._items[(consolidado.business_date.isoformat(), consolidado.filial_id)] = consolidado

    def list_by_date(self, business_date):
        prefix = business_date.isoformat()
        return [value for (date_key, _), value in self._items.items() if date_key == prefix]


class InMemoryProcessedEventRepository:
    def __init__(self) -> None:
        self._items: set[str] = set()

    def has(self, event_id: str) -> bool:
        return event_id in self._items

    def add(self, event_id: str) -> None:
        self._items.add(event_id)


class InMemoryCache:
    def __init__(self) -> None:
        self._items = {}

    def get(self, key: str):
        return self._items.get(key)

    def set(self, key: str, value) -> None:
        self._items[key] = value

    def invalidate_prefix(self, prefix: str) -> None:
        keys = [key for key in self._items if key.startswith(prefix)]
        for key in keys:
            del self._items[key]


class InMemoryMetrics:
    def __init__(self) -> None:
        self._snapshot = ConsolidadoMetricas()

    def increment_processed(self) -> None:
        self._snapshot = ConsolidadoMetricas(
            eventos_processados=self._snapshot.eventos_processados + 1,
            eventos_duplicados=self._snapshot.eventos_duplicados,
            cache_hits=self._snapshot.cache_hits,
            cache_misses=self._snapshot.cache_misses,
        )

    def increment_duplicate(self) -> None:
        self._snapshot = ConsolidadoMetricas(
            eventos_processados=self._snapshot.eventos_processados,
            eventos_duplicados=self._snapshot.eventos_duplicados + 1,
            cache_hits=self._snapshot.cache_hits,
            cache_misses=self._snapshot.cache_misses,
        )

    def increment_cache_hit(self) -> None:
        self._snapshot = ConsolidadoMetricas(
            eventos_processados=self._snapshot.eventos_processados,
            eventos_duplicados=self._snapshot.eventos_duplicados,
            cache_hits=self._snapshot.cache_hits + 1,
            cache_misses=self._snapshot.cache_misses,
        )

    def increment_cache_miss(self) -> None:
        self._snapshot = ConsolidadoMetricas(
            eventos_processados=self._snapshot.eventos_processados,
            eventos_duplicados=self._snapshot.eventos_duplicados,
            cache_hits=self._snapshot.cache_hits,
            cache_misses=self._snapshot.cache_misses + 1,
        )

    def snapshot(self) -> ConsolidadoMetricas:
        return self._snapshot
