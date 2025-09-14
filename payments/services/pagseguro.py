import os


class PagSeguroService:
    def __init__(self):
        self.email = os.getenv('PAGSEGURO_EMAIL')
        self.token = os.getenv('PAGSEGURO_TOKEN')
        self.env = os.getenv('PAGSEGURO_ENV', 'sandbox')
        self.notification_url = os.getenv('PAGSEGURO_NOTIFICATION_URL')

    def create_checkout(self, payment):
        # Placeholder: Integrate PagSeguro REST to generate checkout / payment link
        # Return a mocked URL for local testing
        return f"/payments/fake-gateway/{payment.id}/"

    def handle_webhook(self, request):
        # Parse notification and map to payment status
        # In production, verify signature/token with PagSeguro
        return {'reference': request.GET.get('reference'), 'status': request.GET.get('status')}

