# Itunes RSS Feed

A playground app to fetch *customer reviews* on IOS Apps. Using *https://itunes.apple.com/us/rss/customerreviews/id=APPID/sortBy=mostRecent/page=PAGENUMBER/json* to fetch the data.

![AppAnime](./docs/app_anime.gif)

## Features
- Can add apps by *ID*
- Can select specific time interval (*e.g.* last **48 hours**, **7 days**, etc.)

## Quick overview

![Overview](./docs/overview.png)

## Scripts

### Spin up the apps

```sh
docker compose up -d
# Open localhost:5173 on your browser
```

### Stop the servers

```sh
docker compose down
```

### For tests

```sh
cd backend
docker build -t ios-rss-feed-backend .
docker run --rm ios-rss-feed-backend pytest
```

## Data

Current version is using *SQLite* and the data is stored in a docker volume. One can delete it after stopping the servers with:


```sh
docker volume rm ios-rss-feed-sqldata
```

## 3rd party dependencies

Backend
- [fastapi](https://fastapi.tiangolo.com/): faster Backend in Python
- [uvicorn](https://uvicorn.dev/): Asynchronous server to launch Fastapi
- [pydantic](): Data validation
- [sqlmodel](https://sqlmodel.tiangolo.com/): Easy to use ORM
- [requests](https://docs.python-requests.org/en/latest/index.html): Http for humans 
- [pytest](https://docs.pytest.org/en/stable/): easy to write tests


## TODO

- Add refresh button
- Add *background_task* for auto refresh
- Add *cron* for schedule refresh
- Handle app deletion
- Add search by *app_id*, *review data*, etc.
- Use proper db (*e.g* postgreSQL)
- Auth and access control
- Charts and stats