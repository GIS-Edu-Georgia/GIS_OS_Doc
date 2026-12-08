# HTTP methods in the GIS stack

HTTP request methods (also called HTTP verbs) are the standard way a client (a browser, QGIS, curl) tells a server (Nginx, GeoServer) what action it wants to perform on a particular resource. In our GIS stack each method has its own critical role. Let's break them down from a practical angle.

## 1. The main methods and what they are for

| Method | What it does | Use in GIS |
|---|---|---|
| GET | requests data | The most common: fetching map tiles, the GetCapabilities request. |
| POST | sends data to the server | Authentication: submitting the login form. SLD: uploading complex styles. |
| PUT | updates an existing resource | REST API: changing the settings of an existing layer in GeoServer. |
| DELETE | deletes a resource | Administration: deleting a layer or workspace through the API. |
| OPTIONS | checks permissions (CORS) | The browser asks Nginx: "am I allowed to fetch this map from another domain?" |

## 2. How do we use them in specific services?

### GeoServer & Tomcat

GeoServer works mainly with GET (displaying maps), but managing it (the REST API) requires POST, PUT and DELETE.

- **Problem:** Tomcat often blocks the PUT and DELETE methods for security reasons.
- **Solution:** the corresponding HTTP methods must be allowed in `web.xml`, so that you can configure GeoServer remotely with code.

### Nginx & Caddy (the reverse proxy role)

Web servers act as a "filter". You can tell Nginx: "allow the public only GET, and block POST/PUT for everyone except my IP".

Nginx example (read-only for the public):

```nginx
location /geoserver/wms {
    limit_except GET POST {
        deny all;
    }
    proxy_pass http://127.0.0.1:8080/geoserver/wms;
}
```

**Caddy (the modern approach):** managing methods in Caddy is much simpler. It handles OPTIONS (CORS) requests automatically, which in Nginx you have to write by hand.

## 3. Why does this cause you problems with authentication?

In your case, when you click Login:

1. The browser sends a POST request to `/j_spring_security_check`.
2. Nginx must forward this POST to GeoServer.
3. If `proxy_set_header` or `proxy_redirect` is wrong in your configuration, Nginx may turn this request into a GET (during a redirect), which breaks authentication.

## 4. How to use curl to test these methods

curl lets you "pretend" and call the server with any method:

GET request (standard):

```bash
curl -X GET "https://10.116.12.45/geoserver/web/"
```

POST request (for testing):

```bash
curl -X POST -d "username=admin&password=geoserver" "https://10.116.12.45/geoserver/j_spring_security_check"
```

OPTIONS (to check CORS):

```bash
curl -X OPTIONS -i "https://10.116.12.45/geoserver/wms"
```

(If you see `Access-Control-Allow-Methods` in the response, Nginx is passing the methods through correctly.)
