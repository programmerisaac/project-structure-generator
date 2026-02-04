# 📘 Usage Examples & Cookbook

## Table of Contents
1. [Basic Examples](#basic-examples)
2. [Django Projects](#django-projects)
3. [API Projects](#api-projects)
4. [Frontend Projects](#frontend-projects)
5. [Advanced Usage](#advanced-usage)

---

## Basic Examples

### Example 1: Simple Python Project

```bash
python simple_structure_builder.py
```

Paste:
```
my-python-project/
    src/
        __init__.py
        main.py
        utils.py
        config.py
    tests/
        __init__.py
        test_main.py
        test_utils.py
    docs/
        README.md
        CONTRIBUTING.md
    .gitignore
    requirements.txt
    setup.py
    README.md
END
```

### Example 2: Microservice Structure

```
user-service/
    app/
        __init__.py
        main.py
        api/
            __init__.py
            routes.py
            dependencies.py
        core/
            __init__.py
            config.py
            security.py
        models/
            __init__.py
            user.py
        schemas/
            __init__.py
            user.py
        services/
            __init__.py
            user_service.py
    tests/
        __init__.py
        test_api.py
    .env
    .env.example
    requirements.txt
    Dockerfile
    docker-compose.yml
    README.md
```

---

## Django Projects

### Example 3: Django SaaS (Like Your onehux-ai)

```bash
python batch_structure_builder.py --template django-saas --output ~/my-saas-app
```

Or manually:
```
my-saas/
    manage.py
    requirements.txt
    .env
    .env.example
    .gitignore
    docker-compose.yml
    Dockerfile
    README.md
    core/
        __init__.py
        models.py
        views.py
        urls.py
        admin.py
        apps.py
        middleware.py
        context_processors.py
        tasks.py
        templates/
            core/
                base.html
                landing.html
                partials/
                    navbar.html
                    footer.html
    accounts/
        __init__.py
        models.py
        views.py
        urls.py
        admin.py
        apps.py
        forms.py
        services.py
        templates/
            accounts/
                login.html
                register.html
                dashboard.html
                profile.html
    api/
        __init__.py
        serializers.py
        views.py
        urls.py
        permissions.py
    billing/
        __init__.py
        models.py
        views.py
        urls.py
        services.py
        webhooks.py
        templates/
            billing/
                plans.html
                subscription.html
    static/
        css/
            tailwind.css
            custom.css
        js/
            app.js
            htmx-config.js
        images/
            logo.png
    templates/
        base.html
    config/
        __init__.py
        settings.py
        urls.py
        wsgi.py
        asgi.py
        celery.py
```

### Example 4: Django + HTMX + Alpine.js

```
htmx-app/
    manage.py
    requirements.txt
    app/
        __init__.py
        models.py
        views.py
        urls.py
        templates/
            app/
                base.html
                index.html
                components/
                    button.html
                    form.html
                    modal.html
                partials/
                    list-item.html
                    card.html
    static/
        js/
            alpine-components.js
            htmx-config.js
        css/
            tailwind.css
```

---

## API Projects

### Example 5: FastAPI + Microservices

```bash
python batch_structure_builder.py --template fastapi --output ~/my-api
```

### Example 6: RESTful API with Authentication

```
api-project/
    main.py
    requirements.txt
    .env
    app/
        __init__.py
        api/
            __init__.py
            v1/
                __init__.py
                endpoints/
                    __init__.py
                    users.py
                    auth.py
                    items.py
            dependencies.py
        core/
            __init__.py
            config.py
            security.py
            database.py
        models/
            __init__.py
            user.py
            item.py
        schemas/
            __init__.py
            user.py
            token.py
        services/
            __init__.py
            auth_service.py
            email_service.py
        middleware/
            __init__.py
            rate_limit.py
            auth.py
    tests/
        __init__.py
        test_auth.py
        test_users.py
    alembic/
        versions/
        env.py
    Dockerfile
    docker-compose.yml
```

---

## Frontend Projects

### Example 7: React + TypeScript

```
react-app/
    public/
        index.html
        favicon.ico
        manifest.json
    src/
        App.tsx
        App.css
        index.tsx
        index.css
        components/
            Header.tsx
            Footer.tsx
            Button.tsx
            Modal.tsx
        pages/
            Home.tsx
            About.tsx
            Dashboard.tsx
        hooks/
            useAuth.ts
            useApi.ts
            useLocalStorage.ts
        context/
            AuthContext.tsx
            ThemeContext.tsx
        services/
            api.ts
            auth.ts
        utils/
            helpers.ts
            validators.ts
        types/
            index.ts
            api.ts
        styles/
            variables.css
            global.css
    package.json
    tsconfig.json
    .gitignore
    README.md
```

### Example 8: Vue.js Project

```
vue-app/
    public/
        index.html
    src/
        App.vue
        main.js
        components/
            Header.vue
            Footer.vue
            Card.vue
        views/
            Home.vue
            About.vue
        router/
            index.js
        store/
            index.js
            modules/
                auth.js
                user.js
        assets/
            logo.png
        styles/
            main.css
    package.json
    vue.config.js
```

---

## Advanced Usage

### Example 9: Monorepo Structure

Save as `monorepo.txt`:
```
my-monorepo/
    packages/
        backend/
            src/
                main.py
                api.py
            tests/
                test_api.py
            requirements.txt
        frontend/
            src/
                App.js
                index.js
            public/
                index.html
            package.json
        shared/
            utils/
                validators.py
                helpers.py
    docs/
        README.md
        API.md
    scripts/
        deploy.sh
        test.sh
    docker-compose.yml
    .gitignore
```

Run:
```bash
python batch_structure_builder.py monorepo.txt
```

### Example 10: Multiple Projects (Batch Mode)

Save as `batch-projects.txt`:
```
ProjectA:
    src/
        main.py
    tests/
        test_main.py
    README.md

ProjectB:
    app/
        index.js
    public/
        index.html
    package.json

ProjectC:
    api/
        server.py
    static/
        style.css
    README.md
```

Run:
```bash
python batch_structure_builder.py batch-projects.txt --batch
```

### Example 11: AI/ML Project

```
ml-project/
    data/
        raw/
            .gitkeep
        processed/
            .gitkeep
    notebooks/
        01_exploration.ipynb
        02_preprocessing.ipynb
        03_modeling.ipynb
    src/
        __init__.py
        data/
            __init__.py
            loader.py
            preprocessing.py
        models/
            __init__.py
            trainer.py
            predictor.py
        features/
            __init__.py
            engineering.py
        utils/
            __init__.py
            helpers.py
    tests/
        test_data.py
        test_models.py
    models/
        .gitkeep
    requirements.txt
    setup.py
    README.md
```

### Example 12: Full-Stack with AI Integration (Your Use Case!)

```
ai-saas-platform/
    manage.py
    requirements.txt
    .env.example
    docker-compose.yml
    core/
        __init__.py
        models.py
        views.py
        middleware.py
    accounts/
        __init__.py
        models.py
        views.py
        services.py
    knowledge/
        __init__.py
        models.py
        services.py
        tasks.py
        embeddings/
            __init__.py
            generator.py
            storage.py
    chat/
        __init__.py
        models.py
        services.py
        api.py
        websockets.py
    ai/
        __init__.py
        llm/
            __init__.py
            openai_client.py
            anthropic_client.py
        rag/
            __init__.py
            retriever.py
            generator.py
        agents/
            __init__.py
            base_agent.py
            chat_agent.py
    vector_db/
        __init__.py
        pinecone_client.py
        qdrant_client.py
    analytics/
        __init__.py
        models.py
        services.py
    billing/
        __init__.py
        models.py
        stripe_service.py
    static/
        css/
            tailwind.css
        js/
            app.js
            htmx-config.js
    templates/
        base.html
```

---

## Tips for Your Specific Use Case

Since you're building AI SaaS with Django + HTMX + Channels:

### Create Your Base Template:

```bash
python simple_structure_builder.py
```

Then paste:
```
ai-saas/
    manage.py
    requirements.txt
    .env
    docker-compose.yml
    core/
        templates/
            core/
                base.html
                components/
                    button.html
                    modal.html
                    loading.html
    accounts/
        templates/
            accounts/
                login.html
                register.html
    chat/
        models.py
        consumers.py
        routing.py
        templates/
            chat/
                interface.html
                partials/
                    message.html
    knowledge/
        services.py
        tasks.py
    ai/
        llm_service.py
        rag_service.py
    static/
        js/
            htmx-config.js
            alpine-init.js
        css/
            tailwind.css
END
```

---

## 🎓 Pro Tips

1. **Always review the preview** before confirming
2. **Use consistent indentation** (4 spaces recommended)
3. **Files need extensions** (.py, .js, etc.)
4. **Directories don't need trailing slashes** (but they're supported)
5. **Save frequently-used structures** as text files for reuse
6. **Combine with templates** for rapid prototyping

---

Happy coding! 🚀


