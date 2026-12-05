"""مولّد تلقائياً — مكتبة jupyter_kernel_gateway لـ APL.

مكتبة kernel_gateway للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية kernel_gateway، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

JUPYTER_KERNEL_GATEWAY_FUNCS = {
    "كيرنيل_جاتيوي_أساس_هاندليرس_API_فيرسيون_هاندلير": "kernel_gateway.base.handlers.APIVersionHandler",
    "كيرنيل_جاتيوي_أساس_هاندليرس_نوت_فاوند_هاندلير": "kernel_gateway.base.handlers.NotFoundHandler",
    "كيرنيل_جاتيوي_أساس_هاندليرس_نوت_فاوند_هاندلير_بريبار": "kernel_gateway.base.handlers.NotFoundHandler.prepare",
    "كيرنيل_جاتيوي_جاتيوياب_كيرنيل_جاتيوي_اب": "kernel_gateway.gatewayapp.KernelGatewayApp",
    "كيرنيل_جاتيوي_جاتيوياب_كيرنيل_جاتيوي_اب_أساس_ورل_افتراضي": "kernel_gateway.gatewayapp.KernelGatewayApp.base_url_default",
    "كيرنيل_جاتيوي_جاتيوياب_كيرنيل_جاتيوي_اب_أقصى_اج_افتراضي": "kernel_gateway.gatewayapp.KernelGatewayApp.max_age_default",
    "كيرنيل_جاتيوي_جاتيوياب_كيرنيل_جاتيوي_اب_أقصى_كيرنيلس_افتراضي": "kernel_gateway.gatewayapp.KernelGatewayApp.max_kernels_default",
    "كيرنيل_جاتيوي_جاتيوياب_كيرنيل_جاتيوي_اب_إيقاف": "kernel_gateway.gatewayapp.KernelGatewayApp.stop",
    "كيرنيل_جاتيوي_جاتيوياب_كيرنيل_جاتيوي_اب_ابي_افتراضي": "kernel_gateway.gatewayapp.KernelGatewayApp.api_default",
    "كيرنيل_جاتيوي_جاتيوياب_كيرنيل_جاتيوي_اب_ابي_تشانجيد": "kernel_gateway.gatewayapp.KernelGatewayApp.api_changed",
    "كيرنيل_جاتيوي_جاتيوياب_كيرنيل_جاتيوي_اب_اسينك_شوتدون": "kernel_gateway.gatewayapp.KernelGatewayApp.async_shutdown",
    "كيرنيل_جاتيوي_جاتيوياب_كيرنيل_جاتيوي_اب_افتراضي_كيرنيل_اسم_افتراضي": "kernel_gateway.gatewayapp.KernelGatewayApp.default_kernel_name_default",
    "كيرنيل_جاتيوي_جاتيوياب_كيرنيل_جاتيوي_اب_الو_كريدينتيالس_افتراضي": "kernel_gateway.gatewayapp.KernelGatewayApp.allow_credentials_default",
    "كيرنيل_جاتيوي_جاتيوياب_كيرنيل_جاتيوي_اب_الو_ميثودس_افتراضي": "kernel_gateway.gatewayapp.KernelGatewayApp.allow_methods_default",
    "كيرنيل_جاتيوي_جاتيوياب_كيرنيل_جاتيوي_اب_الو_هيديرس_افتراضي": "kernel_gateway.gatewayapp.KernelGatewayApp.allow_headers_default",
    "كيرنيل_جاتيوي_جاتيوياب_كيرنيل_جاتيوي_اب_الو_وريجين_افتراضي": "kernel_gateway.gatewayapp.KernelGatewayApp.allow_origin_default",
    "كيرنيل_جاتيوي_جاتيوياب_كيرنيل_جاتيوي_اب_بدء": "kernel_gateway.gatewayapp.KernelGatewayApp.start",
    "كيرنيل_جاتيوي_جاتيوياب_كيرنيل_جاتيوي_اب_بدء_اب": "kernel_gateway.gatewayapp.KernelGatewayApp.start_app",
    "كيرنيل_جاتيوي_جاتيوياب_كيرنيل_جاتيوي_اب_بريسباون_عدد_افتراضي": "kernel_gateway.gatewayapp.KernelGatewayApp.prespawn_count_default",
    "كيرنيل_جاتيوي_جاتيوياب_كيرنيل_جاتيوي_اب_بورت_افتراضي": "kernel_gateway.gatewayapp.KernelGatewayApp.port_default",
    "كيرنيل_جاتيوي_جاتيوياب_كيرنيل_جاتيوي_اب_بورت_ريتريس_افتراضي": "kernel_gateway.gatewayapp.KernelGatewayApp.port_retries_default",
    "كيرنيل_جاتيوي_جاتيوياب_كيرنيل_جاتيوي_اب_تروست_كسهيديرس_افتراضي": "kernel_gateway.gatewayapp.KernelGatewayApp.trust_xheaders_default",
    "كيرنيل_جاتيوي_جاتيوياب_كيرنيل_جاتيوي_اب_سل_فيرسيون_افتراضي": "kernel_gateway.gatewayapp.KernelGatewayApp.ssl_version_default",
    "كيرنيل_جاتيوي_جاتيوياب_كيرنيل_جاتيوي_اب_سيد_وري_افتراضي": "kernel_gateway.gatewayapp.KernelGatewayApp.seed_uri_default",
    "كيرنيل_جاتيوي_جاتيوياب_كيرنيل_جاتيوي_اب_سيرتفيل_افتراضي": "kernel_gateway.gatewayapp.KernelGatewayApp.certfile_default",
    "كيرنيل_جاتيوي_جاتيوياب_كيرنيل_جاتيوي_اب_شوتدون": "kernel_gateway.gatewayapp.KernelGatewayApp.shutdown",
    "كيرنيل_جاتيوي_جاتيوياب_كيرنيل_جاتيوي_اب_فورك_كيرنيل_اسم_افتراضي": "kernel_gateway.gatewayapp.KernelGatewayApp.force_kernel_name_default",
    "كيرنيل_جاتيوي_جاتيوياب_كيرنيل_جاتيوي_اب_كلينت_كا_افتراضي": "kernel_gateway.gatewayapp.KernelGatewayApp.client_ca_default",
    "كيرنيل_جاتيوي_جاتيوياب_كيرنيل_جاتيوي_اب_كيفيل_افتراضي": "kernel_gateway.gatewayapp.KernelGatewayApp.keyfile_default",
    "كيرنيل_جاتيوي_جاتيوياب_كيرنيل_جاتيوي_اب_يب_افتراضي": "kernel_gateway.gatewayapp.KernelGatewayApp.ip_default",
    "كيرنيل_جاتيوي_جاتيوياب_كيرنيل_جاتيوي_اب_يكسبوس_هيديرس_افتراضي": "kernel_gateway.gatewayapp.KernelGatewayApp.expose_headers_default",
    "كيرنيل_جاتيوي_جاتيوياب_كيرنيل_جاتيوي_اب_ينف_بروسيس_وهيتيليست_افتراضي": "kernel_gateway.gatewayapp.KernelGatewayApp.env_process_whitelist_default",
    "كيرنيل_جاتيوي_جاتيوياب_كيرنيل_جاتيوي_اب_ينيت_سيجنال": "kernel_gateway.gatewayapp.KernelGatewayApp.init_signal",
    "كيرنيل_جاتيوي_جاتيوياب_كيرنيل_جاتيوي_اب_ينيت_كونفيجورابليس": "kernel_gateway.gatewayapp.KernelGatewayApp.init_configurables",
    "كيرنيل_جاتيوي_جاتيوياب_كيرنيل_جاتيوي_اب_ينيت_هتب_سيرفير": "kernel_gateway.gatewayapp.KernelGatewayApp.init_http_server",
    "كيرنيل_جاتيوي_جاتيوياب_كيرنيل_جاتيوي_اب_ينيت_ويباب": "kernel_gateway.gatewayapp.KernelGatewayApp.init_webapp",
    "كيرنيل_جاتيوي_جاتيوياب_كيرنيل_جاتيوي_اب_ينيت_يو_لوب": "kernel_gateway.gatewayapp.KernelGatewayApp.init_io_loop",
    "كيرنيل_جاتيوي_جاتيوياب_كيرنيل_جاتيوي_اب_ينيتياليز": "kernel_gateway.gatewayapp.KernelGatewayApp.initialize",
    "كيرنيل_جاتيوي_جوبيتير_ويبسوكيت_إنشاء_بيرسوناليتي": "kernel_gateway.jupyter_websocket.create_personality",
    "كيرنيل_جاتيوي_جوبيتير_ويبسوكيت_جوبيتير_ويبسوكيت_بيرسوناليتي": "kernel_gateway.jupyter_websocket.JupyterWebsocketPersonality",
    "كيرنيل_جاتيوي_جوبيتير_ويبسوكيت_جوبيتير_ويبسوكيت_بيرسوناليتي_إنشاء_ريكويست_هاندليرس": "kernel_gateway.jupyter_websocket.JupyterWebsocketPersonality.create_request_handlers",
    "كيرنيل_جاتيوي_جوبيتير_ويبسوكيت_جوبيتير_ويبسوكيت_بيرسوناليتي_شاولد_سيد_سيل": "kernel_gateway.jupyter_websocket.JupyterWebsocketPersonality.should_seed_cell",
    "كيرنيل_جاتيوي_جوبيتير_ويبسوكيت_جوبيتير_ويبسوكيت_بيرسوناليتي_شوتدون": "kernel_gateway.jupyter_websocket.JupyterWebsocketPersonality.shutdown",
    "كيرنيل_جاتيوي_جوبيتير_ويبسوكيت_جوبيتير_ويبسوكيت_بيرسوناليتي_قائمة_كيرنيلس_افتراضي": "kernel_gateway.jupyter_websocket.JupyterWebsocketPersonality.list_kernels_default",
    "كيرنيل_جاتيوي_جوبيتير_ويبسوكيت_جوبيتير_ويبسوكيت_بيرسوناليتي_ينف_وهيتيليست_افتراضي": "kernel_gateway.jupyter_websocket.JupyterWebsocketPersonality.env_whitelist_default",
    "كيرنيل_جاتيوي_جوبيتير_ويبسوكيت_جوبيتير_ويبسوكيت_بيرسوناليتي_ينيت_كونفيجورابليس": "kernel_gateway.jupyter_websocket.JupyterWebsocketPersonality.init_configurables",
    "كيرنيل_جاتيوي_جوبيتير_ويبسوكيت_هاندليرس_API_يامل_هاندلير": "kernel_gateway.jupyter_websocket.handlers.APIYamlHandler",
    "كيرنيل_جاتيوي_جوبيتير_ويبسوكيت_هاندليرس_API_يامل_هاندلير_جلب_ريساورك_ميتاداتا": "kernel_gateway.jupyter_websocket.handlers.APIYamlHandler.get_resource_metadata",
    "كيرنيل_جاتيوي_جوبيتير_ويبسوكيت_هاندليرس_أساس_سبيك_هاندلير": "kernel_gateway.jupyter_websocket.handlers.BaseSpecHandler",
    "كيرنيل_جاتيوي_جوبيتير_ويبسوكيت_هاندليرس_أساس_سبيك_هاندلير_جلب": "kernel_gateway.jupyter_websocket.handlers.BaseSpecHandler.get",
    "كيرنيل_جاتيوي_جوبيتير_ويبسوكيت_هاندليرس_أساس_سبيك_هاندلير_جلب_ريساورك_ميتاداتا": "kernel_gateway.jupyter_websocket.handlers.BaseSpecHandler.get_resource_metadata",
    "كيرنيل_جاتيوي_جوبيتير_ويبسوكيت_هاندليرس_أساس_سبيك_هاندلير_خيارات": "kernel_gateway.jupyter_websocket.handlers.BaseSpecHandler.options",
    "كيرنيل_جاتيوي_جوبيتير_ويبسوكيت_هاندليرس_أساس_سبيك_هاندلير_ينيتياليز": "kernel_gateway.jupyter_websocket.handlers.BaseSpecHandler.initialize",
    "كيرنيل_جاتيوي_جوبيتير_ويبسوكيت_هاندليرس_سبيك_جسون_هاندلير": "kernel_gateway.jupyter_websocket.handlers.SpecJsonHandler",
    "كيرنيل_جاتيوي_جوبيتير_ويبسوكيت_هاندليرس_سبيك_جسون_هاندلير_جلب_ريساورك_ميتاداتا": "kernel_gateway.jupyter_websocket.handlers.SpecJsonHandler.get_resource_metadata",
    "كيرنيل_جاتيوي_سيرفيسيس_سيسيونس_سيسيونماناجير_سيسيون_ماناجير": "kernel_gateway.services.sessions.sessionmanager.SessionManager",
    "كيرنيل_جاتيوي_سيرفيسيس_سيسيونس_سيسيونماناجير_سيسيون_ماناجير_إنشاء_سيسيون": "kernel_gateway.services.sessions.sessionmanager.SessionManager.create_session",
    "كيرنيل_جاتيوي_سيرفيسيس_سيسيونس_سيسيونماناجير_سيسيون_ماناجير_احذف_سيسيون": "kernel_gateway.services.sessions.sessionmanager.SessionManager.delete_session",
    "كيرنيل_جاتيوي_سيرفيسيس_سيسيونس_سيسيونماناجير_سيسيون_ماناجير_جديد_سيسيون_يد": "kernel_gateway.services.sessions.sessionmanager.SessionManager.new_session_id",
    "كيرنيل_جاتيوي_سيرفيسيس_سيسيونس_سيسيونماناجير_سيسيون_ماناجير_جلب_سيسيون": "kernel_gateway.services.sessions.sessionmanager.SessionManager.get_session",
    "كيرنيل_جاتيوي_سيرفيسيس_سيسيونس_سيسيونماناجير_سيسيون_ماناجير_جلب_سيسيون_حسب_مفتاح": "kernel_gateway.services.sessions.sessionmanager.SessionManager.get_session_by_key",
    "كيرنيل_جاتيوي_سيرفيسيس_سيسيونس_سيسيونماناجير_سيسيون_ماناجير_حدّث_سيسيون": "kernel_gateway.services.sessions.sessionmanager.SessionManager.update_session",
    "كيرنيل_جاتيوي_سيرفيسيس_سيسيونس_سيسيونماناجير_سيسيون_ماناجير_رو_إلى_موديل": "kernel_gateway.services.sessions.sessionmanager.SessionManager.row_to_model",
    "كيرنيل_جاتيوي_سيرفيسيس_سيسيونس_سيسيونماناجير_سيسيون_ماناجير_ساف_سيسيون": "kernel_gateway.services.sessions.sessionmanager.SessionManager.save_session",
    "كيرنيل_جاتيوي_سيرفيسيس_سيسيونس_سيسيونماناجير_سيسيون_ماناجير_سيسيون_يكسيستس": "kernel_gateway.services.sessions.sessionmanager.SessionManager.session_exists",
    "كيرنيل_جاتيوي_سيرفيسيس_سيسيونس_سيسيونماناجير_سيسيون_ماناجير_قائمة_سيسيونس": "kernel_gateway.services.sessions.sessionmanager.SessionManager.list_sessions",
    "كيرنيل_جاتيوي_سيرفيسيس_سيسيونس_هاندليرس_سيسيون_روت_هاندلير": "kernel_gateway.services.sessions.handlers.SessionRootHandler",
    "كيرنيل_جاتيوي_سيرفيسيس_سيسيونس_هاندليرس_سيسيون_روت_هاندلير_جلب": "kernel_gateway.services.sessions.handlers.SessionRootHandler.get",
    "كيرنيل_جاتيوي_سيرفيسيس_كيرنيلس_بول_كيرنيل_بول": "kernel_gateway.services.kernels.pool.KernelPool",
    "كيرنيل_جاتيوي_سيرفيسيس_كيرنيلس_بول_كيرنيل_بول_شوتدون": "kernel_gateway.services.kernels.pool.KernelPool.shutdown",
    "كيرنيل_جاتيوي_سيرفيسيس_كيرنيلس_بول_كيرنيل_بول_ينيتياليز": "kernel_gateway.services.kernels.pool.KernelPool.initialize",
    "كيرنيل_جاتيوي_سيرفيسيس_كيرنيلس_بول_ماناجيد_كيرنيل_بول": "kernel_gateway.services.kernels.pool.ManagedKernelPool",
    "كيرنيل_جاتيوي_سيرفيسيس_كيرنيلس_بول_ماناجيد_كيرنيل_بول_إنشاء_عند_ريبلي": "kernel_gateway.services.kernels.pool.ManagedKernelPool.create_on_reply",
    "كيرنيل_جاتيوي_سيرفيسيس_كيرنيلس_بول_ماناجيد_كيرنيل_بول_اكوير": "kernel_gateway.services.kernels.pool.ManagedKernelPool.acquire",
    "كيرنيل_جاتيوي_سيرفيسيس_كيرنيلس_بول_ماناجيد_كيرنيل_بول_ريليس": "kernel_gateway.services.kernels.pool.ManagedKernelPool.release",
    "كيرنيل_جاتيوي_سيرفيسيس_كيرنيلس_بول_ماناجيد_كيرنيل_بول_شوتدون": "kernel_gateway.services.kernels.pool.ManagedKernelPool.shutdown",
    "كيرنيل_جاتيوي_سيرفيسيس_كيرنيلس_بول_ماناجيد_كيرنيل_بول_عند_ريكف": "kernel_gateway.services.kernels.pool.ManagedKernelPool.on_recv",
    "كيرنيل_جاتيوي_سيرفيسيس_كيرنيلس_بول_ماناجيد_كيرنيل_بول_ينيتياليز": "kernel_gateway.services.kernels.pool.ManagedKernelPool.initialize",
    "كيرنيل_جاتيوي_سيرفيسيس_كيرنيلس_ماناجير_سيدينج_مابينج_كيرنيل_ماناجير": "kernel_gateway.services.kernels.manager.SeedingMappingKernelManager",
    "كيرنيل_جاتيوي_سيرفيسيس_كيرنيلس_ماناجير_سيدينج_مابينج_كيرنيل_ماناجير_بدء_سيديد_كيرنيل": "kernel_gateway.services.kernels.manager.SeedingMappingKernelManager.start_seeded_kernel",
    "كيرنيل_جاتيوي_سيرفيسيس_كيرنيلس_ماناجير_سيدينج_مابينج_كيرنيل_ماناجير_بدء_كيرنيل": "kernel_gateway.services.kernels.manager.SeedingMappingKernelManager.start_kernel",
    "كيرنيل_جاتيوي_سيرفيسيس_كيرنيلس_ماناجير_كيرنيل_جاتيوي_IO_لوب_كيرنيل_ماناجير": "kernel_gateway.services.kernels.manager.KernelGatewayIOLoopKernelManager",
    "كيرنيل_جاتيوي_سيرفيسيس_كيرنيلس_هاندليرس_كيرنيل_هاندلير": "kernel_gateway.services.kernels.handlers.KernelHandler",
    "كيرنيل_جاتيوي_سيرفيسيس_كيرنيلس_هاندليرس_كيرنيل_هاندلير_خيارات": "kernel_gateway.services.kernels.handlers.KernelHandler.options",
    "كيرنيل_جاتيوي_سيرفيسيس_كيرنيلس_هاندليرس_مين_كيرنيل_هاندلير": "kernel_gateway.services.kernels.handlers.MainKernelHandler",
    "كيرنيل_جاتيوي_سيرفيسيس_كيرنيلس_هاندليرس_مين_كيرنيل_هاندلير_بوست": "kernel_gateway.services.kernels.handlers.MainKernelHandler.post",
    "كيرنيل_جاتيوي_سيرفيسيس_كيرنيلس_هاندليرس_مين_كيرنيل_هاندلير_جلب": "kernel_gateway.services.kernels.handlers.MainKernelHandler.get",
    "كيرنيل_جاتيوي_سيرفيسيس_كيرنيلس_هاندليرس_مين_كيرنيل_هاندلير_خيارات": "kernel_gateway.services.kernels.handlers.MainKernelHandler.options",
    "كيرنيل_جاتيوي_ميكسينس_CORS_ميكسين": "kernel_gateway.mixins.CORSMixin",
    "كيرنيل_جاتيوي_ميكسينس_CORS_ميكسين_خيارات": "kernel_gateway.mixins.CORSMixin.options",
    "كيرنيل_جاتيوي_ميكسينس_CORS_ميكسين_ضبط_كورس_هيديرس": "kernel_gateway.mixins.CORSMixin.set_cors_headers",
    "كيرنيل_جاتيوي_ميكسينس_JSON_يرورس_ميكسين": "kernel_gateway.mixins.JSONErrorsMixin",
    "كيرنيل_جاتيوي_ميكسينس_JSON_يرورس_ميكسين_اكتب_خطأ": "kernel_gateway.mixins.JSONErrorsMixin.write_error",
    "كيرنيل_جاتيوي_ميكسينس_توكين_اوثوريزاتيون_ميكسين": "kernel_gateway.mixins.TokenAuthorizationMixin",
    "كيرنيل_جاتيوي_ميكسينس_توكين_اوثوريزاتيون_ميكسين_بريبار": "kernel_gateway.mixins.TokenAuthorizationMixin.prepare",
    "كيرنيل_جاتيوي_نوتيبوك_هتب_إنشاء_بيرسوناليتي": "kernel_gateway.notebook_http.create_personality",
    "كيرنيل_جاتيوي_نوتيبوك_هتب_ريكويست_وتيلس_باراميتيريز_مسار": "kernel_gateway.notebook_http.request_utils.parameterize_path",
    "كيرنيل_جاتيوي_نوتيبوك_هتب_ريكويست_وتيلس_بارس_ارجس": "kernel_gateway.notebook_http.request_utils.parse_args",
    "كيرنيل_جاتيوي_نوتيبوك_هتب_ريكويست_وتيلس_بارس_بودي": "kernel_gateway.notebook_http.request_utils.parse_body",
    "كيرنيل_جاتيوي_نوتيبوك_هتب_ريكويست_وتيلس_فورمات_ريكويست": "kernel_gateway.notebook_http.request_utils.format_request",
    "كيرنيل_جاتيوي_نوتيبوك_هتب_ريكويست_وتيلس_هيديرس_إلى_قاموس": "kernel_gateway.notebook_http.request_utils.headers_to_dict",
    "كيرنيل_جاتيوي_نوتيبوك_هتب_سواجير_بارسير_إنشاء_بارسير": "kernel_gateway.notebook_http.swagger.parser.create_parser",
    "كيرنيل_جاتيوي_نوتيبوك_هتب_سواجير_بارسير_سواجير_سيل_بارسير": "kernel_gateway.notebook_http.swagger.parser.SwaggerCellParser",
    "كيرنيل_جاتيوي_نوتيبوك_هتب_سواجير_بارسير_سواجير_سيل_بارسير_جلب_افتراضي_ابي_سبيك": "kernel_gateway.notebook_http.swagger.parser.SwaggerCellParser.get_default_api_spec",
    "كيرنيل_جاتيوي_نوتيبوك_هتب_سواجير_بارسير_سواجير_سيل_بارسير_جلب_سيل_يندبوينت_اند_فيرب": "kernel_gateway.notebook_http.swagger.parser.SwaggerCellParser.get_cell_endpoint_and_verb",
    "كيرنيل_جاتيوي_نوتيبوك_هتب_سواجير_بارسير_سواجير_سيل_بارسير_جلب_مسار_كونتينت": "kernel_gateway.notebook_http.swagger.parser.SwaggerCellParser.get_path_content",
    "كيرنيل_جاتيوي_نوتيبوك_هتب_سواجير_بارسير_سواجير_سيل_بارسير_هل_ابي_ريسبونس_سيل": "kernel_gateway.notebook_http.swagger.parser.SwaggerCellParser.is_api_response_cell",
    "كيرنيل_جاتيوي_نوتيبوك_هتب_سواجير_بارسير_سواجير_سيل_بارسير_هل_ابي_سيل": "kernel_gateway.notebook_http.swagger.parser.SwaggerCellParser.is_api_cell",
    "كيرنيل_جاتيوي_نوتيبوك_هتب_سواجير_بارسير_سواجير_سيل_بارسير_يندبوينت_ريسبونسيس": "kernel_gateway.notebook_http.swagger.parser.SwaggerCellParser.endpoint_responses",
    "كيرنيل_جاتيوي_نوتيبوك_هتب_سواجير_بارسير_سواجير_سيل_بارسير_يندبوينتس": "kernel_gateway.notebook_http.swagger.parser.SwaggerCellParser.endpoints",
    "كيرنيل_جاتيوي_نوتيبوك_هتب_سواجير_بويلديرس_سواجير_سبيك_بويلدير": "kernel_gateway.notebook_http.swagger.builders.SwaggerSpecBuilder",
    "كيرنيل_جاتيوي_نوتيبوك_هتب_سواجير_بويلديرس_سواجير_سبيك_بويلدير_أضف_سيل": "kernel_gateway.notebook_http.swagger.builders.SwaggerSpecBuilder.add_cell",
    "كيرنيل_جاتيوي_نوتيبوك_هتب_سواجير_بويلديرس_سواجير_سبيك_بويلدير_بويلد": "kernel_gateway.notebook_http.swagger.builders.SwaggerSpecBuilder.build",
    "كيرنيل_جاتيوي_نوتيبوك_هتب_سواجير_بويلديرس_سواجير_سبيك_بويلدير_ضبط_افتراضي_تيتل": "kernel_gateway.notebook_http.swagger.builders.SwaggerSpecBuilder.set_default_title",
    "كيرنيل_جاتيوي_نوتيبوك_هتب_سواجير_هاندليرس_سواجير_سبيك_هاندلير": "kernel_gateway.notebook_http.swagger.handlers.SwaggerSpecHandler",
    "كيرنيل_جاتيوي_نوتيبوك_هتب_سواجير_هاندليرس_سواجير_سبيك_هاندلير_جلب": "kernel_gateway.notebook_http.swagger.handlers.SwaggerSpecHandler.get",
    "كيرنيل_جاتيوي_نوتيبوك_هتب_سواجير_هاندليرس_سواجير_سبيك_هاندلير_ينيتياليز": "kernel_gateway.notebook_http.swagger.handlers.SwaggerSpecHandler.initialize",
    "كيرنيل_جاتيوي_نوتيبوك_هتب_سيل_بارسير_API_سيل_بارسير": "kernel_gateway.notebook_http.cell.parser.APICellParser",
    "كيرنيل_جاتيوي_نوتيبوك_هتب_سيل_بارسير_API_سيل_بارسير_جلب_افتراضي_ابي_سبيك": "kernel_gateway.notebook_http.cell.parser.APICellParser.get_default_api_spec",
    "كيرنيل_جاتيوي_نوتيبوك_هتب_سيل_بارسير_API_سيل_بارسير_جلب_سيل_يندبوينت_اند_فيرب": "kernel_gateway.notebook_http.cell.parser.APICellParser.get_cell_endpoint_and_verb",
    "كيرنيل_جاتيوي_نوتيبوك_هتب_سيل_بارسير_API_سيل_بارسير_جلب_مسار_كونتينت": "kernel_gateway.notebook_http.cell.parser.APICellParser.get_path_content",
    "كيرنيل_جاتيوي_نوتيبوك_هتب_سيل_بارسير_API_سيل_بارسير_هل_ابي_ريسبونس_سيل": "kernel_gateway.notebook_http.cell.parser.APICellParser.is_api_response_cell",
    "كيرنيل_جاتيوي_نوتيبوك_هتب_سيل_بارسير_API_سيل_بارسير_هل_ابي_سيل": "kernel_gateway.notebook_http.cell.parser.APICellParser.is_api_cell",
    "كيرنيل_جاتيوي_نوتيبوك_هتب_سيل_بارسير_API_سيل_بارسير_يندبوينت_ريسبونسيس": "kernel_gateway.notebook_http.cell.parser.APICellParser.endpoint_responses",
    "كيرنيل_جاتيوي_نوتيبوك_هتب_سيل_بارسير_API_سيل_بارسير_يندبوينتس": "kernel_gateway.notebook_http.cell.parser.APICellParser.endpoints",
    "كيرنيل_جاتيوي_نوتيبوك_هتب_سيل_بارسير_أول_مسار_بارام_فهرس": "kernel_gateway.notebook_http.cell.parser.first_path_param_index",
    "كيرنيل_جاتيوي_نوتيبوك_هتب_سيل_بارسير_إنشاء_بارسير": "kernel_gateway.notebook_http.cell.parser.create_parser",
    "كيرنيل_جاتيوي_نوتيبوك_هتب_نوتيبوك_HTTP_بيرسوناليتي": "kernel_gateway.notebook_http.NotebookHTTPPersonality",
    "كيرنيل_جاتيوي_نوتيبوك_هتب_نوتيبوك_HTTP_بيرسوناليتي_إنشاء_ريكويست_هاندليرس": "kernel_gateway.notebook_http.NotebookHTTPPersonality.create_request_handlers",
    "كيرنيل_جاتيوي_نوتيبوك_هتب_نوتيبوك_HTTP_بيرسوناليتي_الو_نوتيبوك_دونلود_افتراضي": "kernel_gateway.notebook_http.NotebookHTTPPersonality.allow_notebook_download_default",
    "كيرنيل_جاتيوي_نوتيبوك_هتب_نوتيبوك_HTTP_بيرسوناليتي_ستاتيك_مسار_افتراضي": "kernel_gateway.notebook_http.NotebookHTTPPersonality.static_path_default",
    "كيرنيل_جاتيوي_نوتيبوك_هتب_نوتيبوك_HTTP_بيرسوناليتي_سيل_بارسير_افتراضي": "kernel_gateway.notebook_http.NotebookHTTPPersonality.cell_parser_default",
    "كيرنيل_جاتيوي_نوتيبوك_هتب_نوتيبوك_HTTP_بيرسوناليتي_شاولد_سيد_سيل": "kernel_gateway.notebook_http.NotebookHTTPPersonality.should_seed_cell",
    "كيرنيل_جاتيوي_نوتيبوك_هتب_نوتيبوك_HTTP_بيرسوناليتي_شوتدون": "kernel_gateway.notebook_http.NotebookHTTPPersonality.shutdown",
    "كيرنيل_جاتيوي_نوتيبوك_هتب_نوتيبوك_HTTP_بيرسوناليتي_ينيت_كونفيجورابليس": "kernel_gateway.notebook_http.NotebookHTTPPersonality.init_configurables",
    "كيرنيل_جاتيوي_نوتيبوك_هتب_هاندليرس_نوتيبوك_API_هاندلير": "kernel_gateway.notebook_http.handlers.NotebookAPIHandler",
    "كيرنيل_جاتيوي_نوتيبوك_هتب_هاندليرس_نوتيبوك_API_هاندلير_احذف": "kernel_gateway.notebook_http.handlers.NotebookAPIHandler.delete",
    "كيرنيل_جاتيوي_نوتيبوك_هتب_هاندليرس_نوتيبوك_API_هاندلير_بوت": "kernel_gateway.notebook_http.handlers.NotebookAPIHandler.put",
    "كيرنيل_جاتيوي_نوتيبوك_هتب_هاندليرس_نوتيبوك_API_هاندلير_بوست": "kernel_gateway.notebook_http.handlers.NotebookAPIHandler.post",
    "كيرنيل_جاتيوي_نوتيبوك_هتب_هاندليرس_نوتيبوك_API_هاندلير_جلب": "kernel_gateway.notebook_http.handlers.NotebookAPIHandler.get",
    "كيرنيل_جاتيوي_نوتيبوك_هتب_هاندليرس_نوتيبوك_API_هاندلير_خيارات": "kernel_gateway.notebook_http.handlers.NotebookAPIHandler.options",
    "كيرنيل_جاتيوي_نوتيبوك_هتب_هاندليرس_نوتيبوك_API_هاندلير_عند_ريكف": "kernel_gateway.notebook_http.handlers.NotebookAPIHandler.on_recv",
    "كيرنيل_جاتيوي_نوتيبوك_هتب_هاندليرس_نوتيبوك_API_هاندلير_فينيش_فوتور": "kernel_gateway.notebook_http.handlers.NotebookAPIHandler.finish_future",
    "كيرنيل_جاتيوي_نوتيبوك_هتب_هاندليرس_نوتيبوك_API_هاندلير_يكسيكوت_كود": "kernel_gateway.notebook_http.handlers.NotebookAPIHandler.execute_code",
    "كيرنيل_جاتيوي_نوتيبوك_هتب_هاندليرس_نوتيبوك_API_هاندلير_ينيتياليز": "kernel_gateway.notebook_http.handlers.NotebookAPIHandler.initialize",
    "كيرنيل_جاتيوي_نوتيبوك_هتب_هاندليرس_نوتيبوك_دونلود_هاندلير": "kernel_gateway.notebook_http.handlers.NotebookDownloadHandler",
    "كيرنيل_جاتيوي_نوتيبوك_هتب_هاندليرس_نوتيبوك_دونلود_هاندلير_جلب": "kernel_gateway.notebook_http.handlers.NotebookDownloadHandler.get",
    "كيرنيل_جاتيوي_نوتيبوك_هتب_هاندليرس_نوتيبوك_دونلود_هاندلير_ينيتياليز": "kernel_gateway.notebook_http.handlers.NotebookDownloadHandler.initialize",
    "كيرنيل_جاتيوي_نوتيبوك_هتب_يرورس_كود_يكسيكوتيون_خطأ": "kernel_gateway.notebook_http.errors.CodeExecutionError",
    "كيرنيل_جاتيوي_نوتيبوك_هتب_يرورس_ونسوبورتيد_ميثود_خطأ": "kernel_gateway.notebook_http.errors.UnsupportedMethodError",
}

JUPYTER_KERNEL_GATEWAY_CONSTS = {
    "كيرنيل_جاتيوي_نوتيبوك_هتب_ريكويست_وتيلس_FORM_ورلينكوديد": "kernel_gateway.notebook_http.request_utils.FORM_URLENCODED",
    "كيرنيل_جاتيوي_نوتيبوك_هتب_ريكويست_وتيلس_TEXT_PLAIN": "kernel_gateway.notebook_http.request_utils.TEXT_PLAIN",
    "كيرنيل_جاتيوي_نوتيبوك_هتب_ريكويست_وتيلس_ابليكاتيون_JSON": "kernel_gateway.notebook_http.request_utils.APPLICATION_JSON",
    "كيرنيل_جاتيوي_نوتيبوك_هتب_ريكويست_وتيلس_مولتيبارت_FORM_DATA": "kernel_gateway.notebook_http.request_utils.MULTIPART_FORM_DATA",
}

IMPORT_MODULES = ['kernel_gateway', 'kernel_gateway.base.handlers', 'kernel_gateway.gatewayapp', 'kernel_gateway.jupyter_websocket', 'kernel_gateway.jupyter_websocket.handlers', 'kernel_gateway.mixins', 'kernel_gateway.notebook_http', 'kernel_gateway.notebook_http.cell.parser', 'kernel_gateway.notebook_http.errors', 'kernel_gateway.notebook_http.handlers', 'kernel_gateway.notebook_http.request_utils', 'kernel_gateway.notebook_http.swagger.builders', 'kernel_gateway.notebook_http.swagger.handlers', 'kernel_gateway.notebook_http.swagger.parser', 'kernel_gateway.services.kernels.handlers', 'kernel_gateway.services.kernels.manager', 'kernel_gateway.services.kernels.pool', 'kernel_gateway.services.sessions.handlers', 'kernel_gateway.services.sessions.sessionmanager']
IMPORT_CHECK = r"(?<![\w.])(?:kernel_gateway)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

JUPYTER_KERNEL_GATEWAY_HELP = [
    "# jupyter_kernel_gateway - مكتبة kernel_gateway للغة APL",
]

_JUPYTER_KERNEL_GATEWAY_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _jupyter_kernel_gateway_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in JUPYTER_KERNEL_GATEWAY_CONSTS:
        return JUPYTER_KERNEL_GATEWAY_CONSTS[word]
    if word in JUPYTER_KERNEL_GATEWAY_FUNCS:
        return JUPYTER_KERNEL_GATEWAY_FUNCS[word] + (open_paren or "")
    return match.group(0)


def JUPYTER_KERNEL_GATEWAY_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _JUPYTER_KERNEL_GATEWAY_TOKEN.sub(_jupyter_kernel_gateway_replace, text)
