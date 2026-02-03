# Shopify Token Callback

Servidor mínimo para recibir el callback OAuth de Shopify y guardar el token.

## Uso

1. Instalar dependencias:
```bash
pip install -r requirements.txt
```

2. Exponer el servidor con ngrok:
```bash
ngrok http 8000
```

3. En la UI de Shopify, configurar la redirect URL:
```
https://TU-URL-NGROK.ngrok-free.app/auth/callback
```

4. Correr el servidor:
```bash
uvicorn main:app --reload
```

5. Cuando el cliente autoriza, el token se guarda en `tokens.json`
