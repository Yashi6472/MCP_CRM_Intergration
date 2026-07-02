class TokenVault:

    def get_token(self, tenant_id):

        tokens = {

            101: "salesforce-demo-token",

            102: "hubspot-demo-token"

        }

        return tokens.get(tenant_id)