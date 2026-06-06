if __name__ == '__main__':
    import os
    # Bind to 0.0.0.0 and get port dynamically from the cloud provider
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)