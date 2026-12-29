Last updated: 2026-12-05

# مكتبة jupyter_kernel_gateway للغة APL

مكتبة kernel_gateway للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `kernel_gateway`.

## التثبيت

```
عمار مكتبة تحميل jupyter_kernel_gateway
```

أو من داخل مشروعك:

```apl
استورد kernel_gateway
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `kernel_gateway`، فلازم تكون متسطبة:

```
pip install jupyter-kernel-gateway
```

## الكلمات اللي بتضيفها

**154 عنصراً عربياً** (الدوال: 150، الثوابت: 4).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `كيرنيل_جاتيوي_أساس_هاندليرس_API_فيرسيون_هاندلير` | `kernel_gateway.base.handlers.APIVersionHandler` | دالة |
| `كيرنيل_جاتيوي_أساس_هاندليرس_نوت_فاوند_هاندلير` | `kernel_gateway.base.handlers.NotFoundHandler` | دالة |
| `كيرنيل_جاتيوي_أساس_هاندليرس_نوت_فاوند_هاندلير_بريبار` | `kernel_gateway.base.handlers.NotFoundHandler.prepare` | دالة |
| `كيرنيل_جاتيوي_جاتيوياب_كيرنيل_جاتيوي_اب` | `kernel_gateway.gatewayapp.KernelGatewayApp` | دالة |
| `كيرنيل_جاتيوي_جاتيوياب_كيرنيل_جاتيوي_اب_أساس_ورل_افتراضي` | `kernel_gateway.gatewayapp.KernelGatewayApp.base_url_default` | دالة |
| `كيرنيل_جاتيوي_جاتيوياب_كيرنيل_جاتيوي_اب_أقصى_اج_افتراضي` | `kernel_gateway.gatewayapp.KernelGatewayApp.max_age_default` | دالة |
| `كيرنيل_جاتيوي_جاتيوياب_كيرنيل_جاتيوي_اب_أقصى_كيرنيلس_افتراضي` | `kernel_gateway.gatewayapp.KernelGatewayApp.max_kernels_default` | دالة |
| `كيرنيل_جاتيوي_جاتيوياب_كيرنيل_جاتيوي_اب_إيقاف` | `kernel_gateway.gatewayapp.KernelGatewayApp.stop` | دالة |
| `كيرنيل_جاتيوي_جاتيوياب_كيرنيل_جاتيوي_اب_ابي_افتراضي` | `kernel_gateway.gatewayapp.KernelGatewayApp.api_default` | دالة |
| `كيرنيل_جاتيوي_جاتيوياب_كيرنيل_جاتيوي_اب_ابي_تشانجيد` | `kernel_gateway.gatewayapp.KernelGatewayApp.api_changed` | دالة |
| `كيرنيل_جاتيوي_جاتيوياب_كيرنيل_جاتيوي_اب_اسينك_شوتدون` | `kernel_gateway.gatewayapp.KernelGatewayApp.async_shutdown` | دالة |
| `كيرنيل_جاتيوي_جاتيوياب_كيرنيل_جاتيوي_اب_افتراضي_كيرنيل_اسم_افتراضي` | `kernel_gateway.gatewayapp.KernelGatewayApp.default_kernel_name_default` | دالة |
| `كيرنيل_جاتيوي_جاتيوياب_كيرنيل_جاتيوي_اب_الو_كريدينتيالس_افتراضي` | `kernel_gateway.gatewayapp.KernelGatewayApp.allow_credentials_default` | دالة |
| `كيرنيل_جاتيوي_جاتيوياب_كيرنيل_جاتيوي_اب_الو_ميثودس_افتراضي` | `kernel_gateway.gatewayapp.KernelGatewayApp.allow_methods_default` | دالة |
| `كيرنيل_جاتيوي_جاتيوياب_كيرنيل_جاتيوي_اب_الو_هيديرس_افتراضي` | `kernel_gateway.gatewayapp.KernelGatewayApp.allow_headers_default` | دالة |
| `كيرنيل_جاتيوي_جاتيوياب_كيرنيل_جاتيوي_اب_الو_وريجين_افتراضي` | `kernel_gateway.gatewayapp.KernelGatewayApp.allow_origin_default` | دالة |
| `كيرنيل_جاتيوي_جاتيوياب_كيرنيل_جاتيوي_اب_بدء` | `kernel_gateway.gatewayapp.KernelGatewayApp.start` | دالة |
| `كيرنيل_جاتيوي_جاتيوياب_كيرنيل_جاتيوي_اب_بدء_اب` | `kernel_gateway.gatewayapp.KernelGatewayApp.start_app` | دالة |
| `كيرنيل_جاتيوي_جاتيوياب_كيرنيل_جاتيوي_اب_بريسباون_عدد_افتراضي` | `kernel_gateway.gatewayapp.KernelGatewayApp.prespawn_count_default` | دالة |
| `كيرنيل_جاتيوي_جاتيوياب_كيرنيل_جاتيوي_اب_بورت_افتراضي` | `kernel_gateway.gatewayapp.KernelGatewayApp.port_default` | دالة |
| `كيرنيل_جاتيوي_جاتيوياب_كيرنيل_جاتيوي_اب_بورت_ريتريس_افتراضي` | `kernel_gateway.gatewayapp.KernelGatewayApp.port_retries_default` | دالة |
| `كيرنيل_جاتيوي_جاتيوياب_كيرنيل_جاتيوي_اب_تروست_كسهيديرس_افتراضي` | `kernel_gateway.gatewayapp.KernelGatewayApp.trust_xheaders_default` | دالة |
| `كيرنيل_جاتيوي_جاتيوياب_كيرنيل_جاتيوي_اب_سل_فيرسيون_افتراضي` | `kernel_gateway.gatewayapp.KernelGatewayApp.ssl_version_default` | دالة |
| `كيرنيل_جاتيوي_جاتيوياب_كيرنيل_جاتيوي_اب_سيد_وري_افتراضي` | `kernel_gateway.gatewayapp.KernelGatewayApp.seed_uri_default` | دالة |
| `كيرنيل_جاتيوي_جاتيوياب_كيرنيل_جاتيوي_اب_سيرتفيل_افتراضي` | `kernel_gateway.gatewayapp.KernelGatewayApp.certfile_default` | دالة |
| `كيرنيل_جاتيوي_جاتيوياب_كيرنيل_جاتيوي_اب_شوتدون` | `kernel_gateway.gatewayapp.KernelGatewayApp.shutdown` | دالة |
| `كيرنيل_جاتيوي_جاتيوياب_كيرنيل_جاتيوي_اب_فورك_كيرنيل_اسم_افتراضي` | `kernel_gateway.gatewayapp.KernelGatewayApp.force_kernel_name_default` | دالة |
| `كيرنيل_جاتيوي_جاتيوياب_كيرنيل_جاتيوي_اب_كلينت_كا_افتراضي` | `kernel_gateway.gatewayapp.KernelGatewayApp.client_ca_default` | دالة |
| `كيرنيل_جاتيوي_جاتيوياب_كيرنيل_جاتيوي_اب_كيفيل_افتراضي` | `kernel_gateway.gatewayapp.KernelGatewayApp.keyfile_default` | دالة |
| `كيرنيل_جاتيوي_جاتيوياب_كيرنيل_جاتيوي_اب_يب_افتراضي` | `kernel_gateway.gatewayapp.KernelGatewayApp.ip_default` | دالة |
| `كيرنيل_جاتيوي_جاتيوياب_كيرنيل_جاتيوي_اب_يكسبوس_هيديرس_افتراضي` | `kernel_gateway.gatewayapp.KernelGatewayApp.expose_headers_default` | دالة |
| `كيرنيل_جاتيوي_جاتيوياب_كيرنيل_جاتيوي_اب_ينف_بروسيس_وهيتيليست_افتراضي` | `kernel_gateway.gatewayapp.KernelGatewayApp.env_process_whitelist_default` | دالة |
| `كيرنيل_جاتيوي_جاتيوياب_كيرنيل_جاتيوي_اب_ينيت_سيجنال` | `kernel_gateway.gatewayapp.KernelGatewayApp.init_signal` | دالة |
| `كيرنيل_جاتيوي_جاتيوياب_كيرنيل_جاتيوي_اب_ينيت_كونفيجورابليس` | `kernel_gateway.gatewayapp.KernelGatewayApp.init_configurables` | دالة |
| `كيرنيل_جاتيوي_جاتيوياب_كيرنيل_جاتيوي_اب_ينيت_هتب_سيرفير` | `kernel_gateway.gatewayapp.KernelGatewayApp.init_http_server` | دالة |
| `كيرنيل_جاتيوي_جاتيوياب_كيرنيل_جاتيوي_اب_ينيت_ويباب` | `kernel_gateway.gatewayapp.KernelGatewayApp.init_webapp` | دالة |
| `كيرنيل_جاتيوي_جاتيوياب_كيرنيل_جاتيوي_اب_ينيت_يو_لوب` | `kernel_gateway.gatewayapp.KernelGatewayApp.init_io_loop` | دالة |
| `كيرنيل_جاتيوي_جاتيوياب_كيرنيل_جاتيوي_اب_ينيتياليز` | `kernel_gateway.gatewayapp.KernelGatewayApp.initialize` | دالة |
| `كيرنيل_جاتيوي_جوبيتير_ويبسوكيت_إنشاء_بيرسوناليتي` | `kernel_gateway.jupyter_websocket.create_personality` | دالة |
| `كيرنيل_جاتيوي_جوبيتير_ويبسوكيت_جوبيتير_ويبسوكيت_بيرسوناليتي` | `kernel_gateway.jupyter_websocket.JupyterWebsocketPersonality` | دالة |
| `كيرنيل_جاتيوي_جوبيتير_ويبسوكيت_جوبيتير_ويبسوكيت_بيرسوناليتي_إنشاء_ريكويست_هاندليرس` | `kernel_gateway.jupyter_websocket.JupyterWebsocketPersonality.create_request_handlers` | دالة |
| `كيرنيل_جاتيوي_جوبيتير_ويبسوكيت_جوبيتير_ويبسوكيت_بيرسوناليتي_شاولد_سيد_سيل` | `kernel_gateway.jupyter_websocket.JupyterWebsocketPersonality.should_seed_cell` | دالة |
| `كيرنيل_جاتيوي_جوبيتير_ويبسوكيت_جوبيتير_ويبسوكيت_بيرسوناليتي_شوتدون` | `kernel_gateway.jupyter_websocket.JupyterWebsocketPersonality.shutdown` | دالة |
| `كيرنيل_جاتيوي_جوبيتير_ويبسوكيت_جوبيتير_ويبسوكيت_بيرسوناليتي_قائمة_كيرنيلس_افتراضي` | `kernel_gateway.jupyter_websocket.JupyterWebsocketPersonality.list_kernels_default` | دالة |
| `كيرنيل_جاتيوي_جوبيتير_ويبسوكيت_جوبيتير_ويبسوكيت_بيرسوناليتي_ينف_وهيتيليست_افتراضي` | `kernel_gateway.jupyter_websocket.JupyterWebsocketPersonality.env_whitelist_default` | دالة |
| `كيرنيل_جاتيوي_جوبيتير_ويبسوكيت_جوبيتير_ويبسوكيت_بيرسوناليتي_ينيت_كونفيجورابليس` | `kernel_gateway.jupyter_websocket.JupyterWebsocketPersonality.init_configurables` | دالة |
| `كيرنيل_جاتيوي_جوبيتير_ويبسوكيت_هاندليرس_API_يامل_هاندلير` | `kernel_gateway.jupyter_websocket.handlers.APIYamlHandler` | دالة |
| `كيرنيل_جاتيوي_جوبيتير_ويبسوكيت_هاندليرس_API_يامل_هاندلير_جلب_ريساورك_ميتاداتا` | `kernel_gateway.jupyter_websocket.handlers.APIYamlHandler.get_resource_metadata` | دالة |
| `كيرنيل_جاتيوي_جوبيتير_ويبسوكيت_هاندليرس_أساس_سبيك_هاندلير` | `kernel_gateway.jupyter_websocket.handlers.BaseSpecHandler` | دالة |
| `كيرنيل_جاتيوي_جوبيتير_ويبسوكيت_هاندليرس_أساس_سبيك_هاندلير_جلب` | `kernel_gateway.jupyter_websocket.handlers.BaseSpecHandler.get` | دالة |
| `كيرنيل_جاتيوي_جوبيتير_ويبسوكيت_هاندليرس_أساس_سبيك_هاندلير_جلب_ريساورك_ميتاداتا` | `kernel_gateway.jupyter_websocket.handlers.BaseSpecHandler.get_resource_metadata` | دالة |
| `كيرنيل_جاتيوي_جوبيتير_ويبسوكيت_هاندليرس_أساس_سبيك_هاندلير_خيارات` | `kernel_gateway.jupyter_websocket.handlers.BaseSpecHandler.options` | دالة |
| `كيرنيل_جاتيوي_جوبيتير_ويبسوكيت_هاندليرس_أساس_سبيك_هاندلير_ينيتياليز` | `kernel_gateway.jupyter_websocket.handlers.BaseSpecHandler.initialize` | دالة |
| `كيرنيل_جاتيوي_جوبيتير_ويبسوكيت_هاندليرس_سبيك_جسون_هاندلير` | `kernel_gateway.jupyter_websocket.handlers.SpecJsonHandler` | دالة |
| `كيرنيل_جاتيوي_جوبيتير_ويبسوكيت_هاندليرس_سبيك_جسون_هاندلير_جلب_ريساورك_ميتاداتا` | `kernel_gateway.jupyter_websocket.handlers.SpecJsonHandler.get_resource_metadata` | دالة |
| `كيرنيل_جاتيوي_سيرفيسيس_سيسيونس_سيسيونماناجير_سيسيون_ماناجير` | `kernel_gateway.services.sessions.sessionmanager.SessionManager` | دالة |
| `كيرنيل_جاتيوي_سيرفيسيس_سيسيونس_سيسيونماناجير_سيسيون_ماناجير_إنشاء_سيسيون` | `kernel_gateway.services.sessions.sessionmanager.SessionManager.create_session` | دالة |
| `كيرنيل_جاتيوي_سيرفيسيس_سيسيونس_سيسيونماناجير_سيسيون_ماناجير_احذف_سيسيون` | `kernel_gateway.services.sessions.sessionmanager.SessionManager.delete_session` | دالة |
| `كيرنيل_جاتيوي_سيرفيسيس_سيسيونس_سيسيونماناجير_سيسيون_ماناجير_جديد_سيسيون_يد` | `kernel_gateway.services.sessions.sessionmanager.SessionManager.new_session_id` | دالة |
| `كيرنيل_جاتيوي_سيرفيسيس_سيسيونس_سيسيونماناجير_سيسيون_ماناجير_جلب_سيسيون` | `kernel_gateway.services.sessions.sessionmanager.SessionManager.get_session` | دالة |
| `كيرنيل_جاتيوي_سيرفيسيس_سيسيونس_سيسيونماناجير_سيسيون_ماناجير_جلب_سيسيون_حسب_مفتاح` | `kernel_gateway.services.sessions.sessionmanager.SessionManager.get_session_by_key` | دالة |
| `كيرنيل_جاتيوي_سيرفيسيس_سيسيونس_سيسيونماناجير_سيسيون_ماناجير_حدّث_سيسيون` | `kernel_gateway.services.sessions.sessionmanager.SessionManager.update_session` | دالة |
| `كيرنيل_جاتيوي_سيرفيسيس_سيسيونس_سيسيونماناجير_سيسيون_ماناجير_رو_إلى_موديل` | `kernel_gateway.services.sessions.sessionmanager.SessionManager.row_to_model` | دالة |
| `كيرنيل_جاتيوي_سيرفيسيس_سيسيونس_سيسيونماناجير_سيسيون_ماناجير_ساف_سيسيون` | `kernel_gateway.services.sessions.sessionmanager.SessionManager.save_session` | دالة |
| `كيرنيل_جاتيوي_سيرفيسيس_سيسيونس_سيسيونماناجير_سيسيون_ماناجير_سيسيون_يكسيستس` | `kernel_gateway.services.sessions.sessionmanager.SessionManager.session_exists` | دالة |
| `كيرنيل_جاتيوي_سيرفيسيس_سيسيونس_سيسيونماناجير_سيسيون_ماناجير_قائمة_سيسيونس` | `kernel_gateway.services.sessions.sessionmanager.SessionManager.list_sessions` | دالة |
| `كيرنيل_جاتيوي_سيرفيسيس_سيسيونس_هاندليرس_سيسيون_روت_هاندلير` | `kernel_gateway.services.sessions.handlers.SessionRootHandler` | دالة |
| `كيرنيل_جاتيوي_سيرفيسيس_سيسيونس_هاندليرس_سيسيون_روت_هاندلير_جلب` | `kernel_gateway.services.sessions.handlers.SessionRootHandler.get` | دالة |
| `كيرنيل_جاتيوي_سيرفيسيس_كيرنيلس_بول_كيرنيل_بول` | `kernel_gateway.services.kernels.pool.KernelPool` | دالة |
| `كيرنيل_جاتيوي_سيرفيسيس_كيرنيلس_بول_كيرنيل_بول_شوتدون` | `kernel_gateway.services.kernels.pool.KernelPool.shutdown` | دالة |
| `كيرنيل_جاتيوي_سيرفيسيس_كيرنيلس_بول_كيرنيل_بول_ينيتياليز` | `kernel_gateway.services.kernels.pool.KernelPool.initialize` | دالة |
| `كيرنيل_جاتيوي_سيرفيسيس_كيرنيلس_بول_ماناجيد_كيرنيل_بول` | `kernel_gateway.services.kernels.pool.ManagedKernelPool` | دالة |
| `كيرنيل_جاتيوي_سيرفيسيس_كيرنيلس_بول_ماناجيد_كيرنيل_بول_إنشاء_عند_ريبلي` | `kernel_gateway.services.kernels.pool.ManagedKernelPool.create_on_reply` | دالة |
| `كيرنيل_جاتيوي_سيرفيسيس_كيرنيلس_بول_ماناجيد_كيرنيل_بول_اكوير` | `kernel_gateway.services.kernels.pool.ManagedKernelPool.acquire` | دالة |
| `كيرنيل_جاتيوي_سيرفيسيس_كيرنيلس_بول_ماناجيد_كيرنيل_بول_ريليس` | `kernel_gateway.services.kernels.pool.ManagedKernelPool.release` | دالة |
| `كيرنيل_جاتيوي_سيرفيسيس_كيرنيلس_بول_ماناجيد_كيرنيل_بول_شوتدون` | `kernel_gateway.services.kernels.pool.ManagedKernelPool.shutdown` | دالة |
| `كيرنيل_جاتيوي_سيرفيسيس_كيرنيلس_بول_ماناجيد_كيرنيل_بول_عند_ريكف` | `kernel_gateway.services.kernels.pool.ManagedKernelPool.on_recv` | دالة |
| `كيرنيل_جاتيوي_سيرفيسيس_كيرنيلس_بول_ماناجيد_كيرنيل_بول_ينيتياليز` | `kernel_gateway.services.kernels.pool.ManagedKernelPool.initialize` | دالة |
| `كيرنيل_جاتيوي_سيرفيسيس_كيرنيلس_ماناجير_سيدينج_مابينج_كيرنيل_ماناجير` | `kernel_gateway.services.kernels.manager.SeedingMappingKernelManager` | دالة |
| `كيرنيل_جاتيوي_سيرفيسيس_كيرنيلس_ماناجير_سيدينج_مابينج_كيرنيل_ماناجير_بدء_سيديد_كيرنيل` | `kernel_gateway.services.kernels.manager.SeedingMappingKernelManager.start_seeded_kernel` | دالة |
| `كيرنيل_جاتيوي_سيرفيسيس_كيرنيلس_ماناجير_سيدينج_مابينج_كيرنيل_ماناجير_بدء_كيرنيل` | `kernel_gateway.services.kernels.manager.SeedingMappingKernelManager.start_kernel` | دالة |
| `كيرنيل_جاتيوي_سيرفيسيس_كيرنيلس_ماناجير_كيرنيل_جاتيوي_IO_لوب_كيرنيل_ماناجير` | `kernel_gateway.services.kernels.manager.KernelGatewayIOLoopKernelManager` | دالة |
| `كيرنيل_جاتيوي_سيرفيسيس_كيرنيلس_هاندليرس_كيرنيل_هاندلير` | `kernel_gateway.services.kernels.handlers.KernelHandler` | دالة |
| `كيرنيل_جاتيوي_سيرفيسيس_كيرنيلس_هاندليرس_كيرنيل_هاندلير_خيارات` | `kernel_gateway.services.kernels.handlers.KernelHandler.options` | دالة |
| `كيرنيل_جاتيوي_سيرفيسيس_كيرنيلس_هاندليرس_مين_كيرنيل_هاندلير` | `kernel_gateway.services.kernels.handlers.MainKernelHandler` | دالة |
| `كيرنيل_جاتيوي_سيرفيسيس_كيرنيلس_هاندليرس_مين_كيرنيل_هاندلير_بوست` | `kernel_gateway.services.kernels.handlers.MainKernelHandler.post` | دالة |
| `كيرنيل_جاتيوي_سيرفيسيس_كيرنيلس_هاندليرس_مين_كيرنيل_هاندلير_جلب` | `kernel_gateway.services.kernels.handlers.MainKernelHandler.get` | دالة |
| `كيرنيل_جاتيوي_سيرفيسيس_كيرنيلس_هاندليرس_مين_كيرنيل_هاندلير_خيارات` | `kernel_gateway.services.kernels.handlers.MainKernelHandler.options` | دالة |
| `كيرنيل_جاتيوي_ميكسينس_CORS_ميكسين` | `kernel_gateway.mixins.CORSMixin` | دالة |
| `كيرنيل_جاتيوي_ميكسينس_CORS_ميكسين_خيارات` | `kernel_gateway.mixins.CORSMixin.options` | دالة |
| `كيرنيل_جاتيوي_ميكسينس_CORS_ميكسين_ضبط_كورس_هيديرس` | `kernel_gateway.mixins.CORSMixin.set_cors_headers` | دالة |
| `كيرنيل_جاتيوي_ميكسينس_JSON_يرورس_ميكسين` | `kernel_gateway.mixins.JSONErrorsMixin` | دالة |
| `كيرنيل_جاتيوي_ميكسينس_JSON_يرورس_ميكسين_اكتب_خطأ` | `kernel_gateway.mixins.JSONErrorsMixin.write_error` | دالة |
| `كيرنيل_جاتيوي_ميكسينس_توكين_اوثوريزاتيون_ميكسين` | `kernel_gateway.mixins.TokenAuthorizationMixin` | دالة |
| `كيرنيل_جاتيوي_ميكسينس_توكين_اوثوريزاتيون_ميكسين_بريبار` | `kernel_gateway.mixins.TokenAuthorizationMixin.prepare` | دالة |
| `كيرنيل_جاتيوي_نوتيبوك_هتب_إنشاء_بيرسوناليتي` | `kernel_gateway.notebook_http.create_personality` | دالة |
| `كيرنيل_جاتيوي_نوتيبوك_هتب_ريكويست_وتيلس_باراميتيريز_مسار` | `kernel_gateway.notebook_http.request_utils.parameterize_path` | دالة |
| `كيرنيل_جاتيوي_نوتيبوك_هتب_ريكويست_وتيلس_بارس_ارجس` | `kernel_gateway.notebook_http.request_utils.parse_args` | دالة |
| `كيرنيل_جاتيوي_نوتيبوك_هتب_ريكويست_وتيلس_بارس_بودي` | `kernel_gateway.notebook_http.request_utils.parse_body` | دالة |
| `كيرنيل_جاتيوي_نوتيبوك_هتب_ريكويست_وتيلس_فورمات_ريكويست` | `kernel_gateway.notebook_http.request_utils.format_request` | دالة |
| `كيرنيل_جاتيوي_نوتيبوك_هتب_ريكويست_وتيلس_هيديرس_إلى_قاموس` | `kernel_gateway.notebook_http.request_utils.headers_to_dict` | دالة |
| `كيرنيل_جاتيوي_نوتيبوك_هتب_سواجير_بارسير_إنشاء_بارسير` | `kernel_gateway.notebook_http.swagger.parser.create_parser` | دالة |
| `كيرنيل_جاتيوي_نوتيبوك_هتب_سواجير_بارسير_سواجير_سيل_بارسير` | `kernel_gateway.notebook_http.swagger.parser.SwaggerCellParser` | دالة |
| `كيرنيل_جاتيوي_نوتيبوك_هتب_سواجير_بارسير_سواجير_سيل_بارسير_جلب_افتراضي_ابي_سبيك` | `kernel_gateway.notebook_http.swagger.parser.SwaggerCellParser.get_default_api_spec` | دالة |
| `كيرنيل_جاتيوي_نوتيبوك_هتب_سواجير_بارسير_سواجير_سيل_بارسير_جلب_سيل_يندبوينت_اند_فيرب` | `kernel_gateway.notebook_http.swagger.parser.SwaggerCellParser.get_cell_endpoint_and_verb` | دالة |
| `كيرنيل_جاتيوي_نوتيبوك_هتب_سواجير_بارسير_سواجير_سيل_بارسير_جلب_مسار_كونتينت` | `kernel_gateway.notebook_http.swagger.parser.SwaggerCellParser.get_path_content` | دالة |
| `كيرنيل_جاتيوي_نوتيبوك_هتب_سواجير_بارسير_سواجير_سيل_بارسير_هل_ابي_ريسبونس_سيل` | `kernel_gateway.notebook_http.swagger.parser.SwaggerCellParser.is_api_response_cell` | دالة |
| `كيرنيل_جاتيوي_نوتيبوك_هتب_سواجير_بارسير_سواجير_سيل_بارسير_هل_ابي_سيل` | `kernel_gateway.notebook_http.swagger.parser.SwaggerCellParser.is_api_cell` | دالة |
| `كيرنيل_جاتيوي_نوتيبوك_هتب_سواجير_بارسير_سواجير_سيل_بارسير_يندبوينت_ريسبونسيس` | `kernel_gateway.notebook_http.swagger.parser.SwaggerCellParser.endpoint_responses` | دالة |
| `كيرنيل_جاتيوي_نوتيبوك_هتب_سواجير_بارسير_سواجير_سيل_بارسير_يندبوينتس` | `kernel_gateway.notebook_http.swagger.parser.SwaggerCellParser.endpoints` | دالة |
| `كيرنيل_جاتيوي_نوتيبوك_هتب_سواجير_بويلديرس_سواجير_سبيك_بويلدير` | `kernel_gateway.notebook_http.swagger.builders.SwaggerSpecBuilder` | دالة |
| `كيرنيل_جاتيوي_نوتيبوك_هتب_سواجير_بويلديرس_سواجير_سبيك_بويلدير_أضف_سيل` | `kernel_gateway.notebook_http.swagger.builders.SwaggerSpecBuilder.add_cell` | دالة |
| `كيرنيل_جاتيوي_نوتيبوك_هتب_سواجير_بويلديرس_سواجير_سبيك_بويلدير_بويلد` | `kernel_gateway.notebook_http.swagger.builders.SwaggerSpecBuilder.build` | دالة |
| `كيرنيل_جاتيوي_نوتيبوك_هتب_سواجير_بويلديرس_سواجير_سبيك_بويلدير_ضبط_افتراضي_تيتل` | `kernel_gateway.notebook_http.swagger.builders.SwaggerSpecBuilder.set_default_title` | دالة |
| `كيرنيل_جاتيوي_نوتيبوك_هتب_سواجير_هاندليرس_سواجير_سبيك_هاندلير` | `kernel_gateway.notebook_http.swagger.handlers.SwaggerSpecHandler` | دالة |
| `كيرنيل_جاتيوي_نوتيبوك_هتب_سواجير_هاندليرس_سواجير_سبيك_هاندلير_جلب` | `kernel_gateway.notebook_http.swagger.handlers.SwaggerSpecHandler.get` | دالة |
| `كيرنيل_جاتيوي_نوتيبوك_هتب_سواجير_هاندليرس_سواجير_سبيك_هاندلير_ينيتياليز` | `kernel_gateway.notebook_http.swagger.handlers.SwaggerSpecHandler.initialize` | دالة |
| `كيرنيل_جاتيوي_نوتيبوك_هتب_سيل_بارسير_API_سيل_بارسير` | `kernel_gateway.notebook_http.cell.parser.APICellParser` | دالة |
| `كيرنيل_جاتيوي_نوتيبوك_هتب_سيل_بارسير_API_سيل_بارسير_جلب_افتراضي_ابي_سبيك` | `kernel_gateway.notebook_http.cell.parser.APICellParser.get_default_api_spec` | دالة |
| `كيرنيل_جاتيوي_نوتيبوك_هتب_سيل_بارسير_API_سيل_بارسير_جلب_سيل_يندبوينت_اند_فيرب` | `kernel_gateway.notebook_http.cell.parser.APICellParser.get_cell_endpoint_and_verb` | دالة |
| `كيرنيل_جاتيوي_نوتيبوك_هتب_سيل_بارسير_API_سيل_بارسير_جلب_مسار_كونتينت` | `kernel_gateway.notebook_http.cell.parser.APICellParser.get_path_content` | دالة |
| `كيرنيل_جاتيوي_نوتيبوك_هتب_سيل_بارسير_API_سيل_بارسير_هل_ابي_ريسبونس_سيل` | `kernel_gateway.notebook_http.cell.parser.APICellParser.is_api_response_cell` | دالة |
| `كيرنيل_جاتيوي_نوتيبوك_هتب_سيل_بارسير_API_سيل_بارسير_هل_ابي_سيل` | `kernel_gateway.notebook_http.cell.parser.APICellParser.is_api_cell` | دالة |
| `كيرنيل_جاتيوي_نوتيبوك_هتب_سيل_بارسير_API_سيل_بارسير_يندبوينت_ريسبونسيس` | `kernel_gateway.notebook_http.cell.parser.APICellParser.endpoint_responses` | دالة |
| `كيرنيل_جاتيوي_نوتيبوك_هتب_سيل_بارسير_API_سيل_بارسير_يندبوينتس` | `kernel_gateway.notebook_http.cell.parser.APICellParser.endpoints` | دالة |
| `كيرنيل_جاتيوي_نوتيبوك_هتب_سيل_بارسير_أول_مسار_بارام_فهرس` | `kernel_gateway.notebook_http.cell.parser.first_path_param_index` | دالة |
| `كيرنيل_جاتيوي_نوتيبوك_هتب_سيل_بارسير_إنشاء_بارسير` | `kernel_gateway.notebook_http.cell.parser.create_parser` | دالة |
| `كيرنيل_جاتيوي_نوتيبوك_هتب_نوتيبوك_HTTP_بيرسوناليتي` | `kernel_gateway.notebook_http.NotebookHTTPPersonality` | دالة |
| `كيرنيل_جاتيوي_نوتيبوك_هتب_نوتيبوك_HTTP_بيرسوناليتي_إنشاء_ريكويست_هاندليرس` | `kernel_gateway.notebook_http.NotebookHTTPPersonality.create_request_handlers` | دالة |
| `كيرنيل_جاتيوي_نوتيبوك_هتب_نوتيبوك_HTTP_بيرسوناليتي_الو_نوتيبوك_دونلود_افتراضي` | `kernel_gateway.notebook_http.NotebookHTTPPersonality.allow_notebook_download_default` | دالة |
| `كيرنيل_جاتيوي_نوتيبوك_هتب_نوتيبوك_HTTP_بيرسوناليتي_ستاتيك_مسار_افتراضي` | `kernel_gateway.notebook_http.NotebookHTTPPersonality.static_path_default` | دالة |
| `كيرنيل_جاتيوي_نوتيبوك_هتب_نوتيبوك_HTTP_بيرسوناليتي_سيل_بارسير_افتراضي` | `kernel_gateway.notebook_http.NotebookHTTPPersonality.cell_parser_default` | دالة |
| `كيرنيل_جاتيوي_نوتيبوك_هتب_نوتيبوك_HTTP_بيرسوناليتي_شاولد_سيد_سيل` | `kernel_gateway.notebook_http.NotebookHTTPPersonality.should_seed_cell` | دالة |
| `كيرنيل_جاتيوي_نوتيبوك_هتب_نوتيبوك_HTTP_بيرسوناليتي_شوتدون` | `kernel_gateway.notebook_http.NotebookHTTPPersonality.shutdown` | دالة |
| `كيرنيل_جاتيوي_نوتيبوك_هتب_نوتيبوك_HTTP_بيرسوناليتي_ينيت_كونفيجورابليس` | `kernel_gateway.notebook_http.NotebookHTTPPersonality.init_configurables` | دالة |
| `كيرنيل_جاتيوي_نوتيبوك_هتب_هاندليرس_نوتيبوك_API_هاندلير` | `kernel_gateway.notebook_http.handlers.NotebookAPIHandler` | دالة |
| `كيرنيل_جاتيوي_نوتيبوك_هتب_هاندليرس_نوتيبوك_API_هاندلير_احذف` | `kernel_gateway.notebook_http.handlers.NotebookAPIHandler.delete` | دالة |
| `كيرنيل_جاتيوي_نوتيبوك_هتب_هاندليرس_نوتيبوك_API_هاندلير_بوت` | `kernel_gateway.notebook_http.handlers.NotebookAPIHandler.put` | دالة |
| `كيرنيل_جاتيوي_نوتيبوك_هتب_هاندليرس_نوتيبوك_API_هاندلير_بوست` | `kernel_gateway.notebook_http.handlers.NotebookAPIHandler.post` | دالة |
| `كيرنيل_جاتيوي_نوتيبوك_هتب_هاندليرس_نوتيبوك_API_هاندلير_جلب` | `kernel_gateway.notebook_http.handlers.NotebookAPIHandler.get` | دالة |
| `كيرنيل_جاتيوي_نوتيبوك_هتب_هاندليرس_نوتيبوك_API_هاندلير_خيارات` | `kernel_gateway.notebook_http.handlers.NotebookAPIHandler.options` | دالة |
| `كيرنيل_جاتيوي_نوتيبوك_هتب_هاندليرس_نوتيبوك_API_هاندلير_عند_ريكف` | `kernel_gateway.notebook_http.handlers.NotebookAPIHandler.on_recv` | دالة |
| `كيرنيل_جاتيوي_نوتيبوك_هتب_هاندليرس_نوتيبوك_API_هاندلير_فينيش_فوتور` | `kernel_gateway.notebook_http.handlers.NotebookAPIHandler.finish_future` | دالة |
| `كيرنيل_جاتيوي_نوتيبوك_هتب_هاندليرس_نوتيبوك_API_هاندلير_يكسيكوت_كود` | `kernel_gateway.notebook_http.handlers.NotebookAPIHandler.execute_code` | دالة |
| `كيرنيل_جاتيوي_نوتيبوك_هتب_هاندليرس_نوتيبوك_API_هاندلير_ينيتياليز` | `kernel_gateway.notebook_http.handlers.NotebookAPIHandler.initialize` | دالة |
| `كيرنيل_جاتيوي_نوتيبوك_هتب_هاندليرس_نوتيبوك_دونلود_هاندلير` | `kernel_gateway.notebook_http.handlers.NotebookDownloadHandler` | دالة |
| `كيرنيل_جاتيوي_نوتيبوك_هتب_هاندليرس_نوتيبوك_دونلود_هاندلير_جلب` | `kernel_gateway.notebook_http.handlers.NotebookDownloadHandler.get` | دالة |
| `كيرنيل_جاتيوي_نوتيبوك_هتب_هاندليرس_نوتيبوك_دونلود_هاندلير_ينيتياليز` | `kernel_gateway.notebook_http.handlers.NotebookDownloadHandler.initialize` | دالة |
| `كيرنيل_جاتيوي_نوتيبوك_هتب_يرورس_كود_يكسيكوتيون_خطأ` | `kernel_gateway.notebook_http.errors.CodeExecutionError` | دالة |
| `كيرنيل_جاتيوي_نوتيبوك_هتب_يرورس_ونسوبورتيد_ميثود_خطأ` | `kernel_gateway.notebook_http.errors.UnsupportedMethodError` | دالة |
| `كيرنيل_جاتيوي_نوتيبوك_هتب_ريكويست_وتيلس_FORM_ورلينكوديد` | `kernel_gateway.notebook_http.request_utils.FORM_URLENCODED` | ثابت |
| `كيرنيل_جاتيوي_نوتيبوك_هتب_ريكويست_وتيلس_TEXT_PLAIN` | `kernel_gateway.notebook_http.request_utils.TEXT_PLAIN` | ثابت |
| `كيرنيل_جاتيوي_نوتيبوك_هتب_ريكويست_وتيلس_ابليكاتيون_JSON` | `kernel_gateway.notebook_http.request_utils.APPLICATION_JSON` | ثابت |
| `كيرنيل_جاتيوي_نوتيبوك_هتب_ريكويست_وتيلس_مولتيبارت_FORM_DATA` | `kernel_gateway.notebook_http.request_utils.MULTIPART_FORM_DATA` | ثابت |
