from contextlib import asynccontextmanager
from fastapi import FastAPI
from database.connection import Settings
from routes.events import event_router
from routes.users import user_router

# Создаём экземпляр настроек
settings = Settings()


# Создаём менеджер контекста для жизненного цикла приложения
@asynccontextmanager
async def lifespan(app: FastAPI):
    # Код, выполняющийся при запуске приложения
    print("Starting up...")
    await settings.initialize_database()
    print("Database initialized successfully!")
    
    yield  # Здесь приложение работает
    
    # Код, выполняющийся при завершении работы приложения
    print("Shutting down...")


# Передаём lifespan в FastAPI
app = FastAPI(lifespan=lifespan)

# Подключаем маршруты
app.include_router(event_router, prefix="/event")
app.include_router(user_router, prefix="/user")


@app.get("/")
async def root():
    return {"message": "Welcome to the Event Planner API!"}


@app.get("/health")
async def health_check():
    return {"status": "healthy"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="127.0.0.1", port=8080, reload=True)
