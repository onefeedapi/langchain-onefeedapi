"""OneFeedAPI tools. A paid tool is bound to a single pre-approved request."""
import re
from threading import Lock

from langchain_core.tools import tool
from onefeedapi import OneFeedAPI


@tool
def describe_social_api(capability: str) -> dict:
    """Inspect the price and arguments of a public API by exact ID without buying data."""
    for item in OneFeedAPI().catalog():
        if item['id'] == capability:
            pricing = item['pricing']
            return {'id': capability, 'price': pricing['price'],
                    'max_charge': pricing['max_charge'],
                    'parameters': item.get('request_schema', []),
                    'page': item.get('page'), 'status': item.get('status')}
    return {'error': 'Unknown capability'}


def approved_page(capability: str, params: dict, *, max_price: str, request_id: str):
    """Create only after human approval. Never expose this factory to the model."""
    if not re.fullmatch(r'[A-Za-z0-9-]{16,64}', request_id):
        raise ValueError('Use a unique request ID')
    if not re.fullmatch(r'(0|[1-9][0-9]*)(\.[0-9]{1,6})?', max_price) or float(max_price) <= 0:
        raise ValueError('Invalid USD limit')
    frozen = dict(params)
    lock = Lock()

    @tool
    def fetch_approved_page() -> dict:
        """Fetch the one pre-approved page once. Do not retry on error."""
        if not lock.acquire(blocking=False):
            raise RuntimeError('Already attempted. Check the ledger.')
        return OneFeedAPI().call(capability, frozen, max_price=max_price,
                                 idempotency_key=request_id)

    return fetch_approved_page
