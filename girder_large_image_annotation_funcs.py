"""مولّد تلقائياً — مكتبة girder_large_image_annotation لـ APL.

مكتبة girder_large_image_annotation للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية girder_large_image_annotation، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

GIRDER_LARGE_IMAGE_ANNOTATION_FUNCS = {
    "جيردير_لارج_يماج_انوتاتيون_ريست_انوتاتيون_انوتاتيون_ريساورك": "girder_large_image_annotation.rest.annotation.AnnotationResource",
    "جيردير_لارج_يماج_انوتاتيون_ريست_انوتاتيون_انوتاتيون_ريساورك_إنشاء_انوتاتيون": "girder_large_image_annotation.rest.annotation.AnnotationResource.createAnnotation",
    "جيردير_لارج_يماج_انوتاتيون_ريست_انوتاتيون_انوتاتيون_ريساورك_إنشاء_عنصر_انوتاتيونس": "girder_large_image_annotation.rest.annotation.AnnotationResource.createItemAnnotations",
    "جيردير_لارج_يماج_انوتاتيون_ريست_انوتاتيون_انوتاتيون_ريساورك_احذف_انوتاتيون": "girder_large_image_annotation.rest.annotation.AnnotationResource.deleteAnnotation",
    "جيردير_لارج_يماج_انوتاتيون_ريست_انوتاتيون_انوتاتيون_ريساورك_احذف_عنصر_انوتاتيونس": "girder_large_image_annotation.rest.annotation.AnnotationResource.deleteItemAnnotations",
    "جيردير_لارج_يماج_انوتاتيون_ريست_انوتاتيون_انوتاتيون_ريساورك_احذف_فولدير_انوتاتيونس": "girder_large_image_annotation.rest.annotation.AnnotationResource.deleteFolderAnnotations",
    "جيردير_لارج_يماج_انوتاتيون_ريست_انوتاتيون_انوتاتيون_ريساورك_احذف_ميتاداتا": "girder_large_image_annotation.rest.annotation.AnnotationResource.deleteMetadata",
    "جيردير_لارج_يماج_انوتاتيون_ريست_انوتاتيون_انوتاتيون_ريساورك_احذف_ولد_انوتاتيونس": "girder_large_image_annotation.rest.annotation.AnnotationResource.deleteOldAnnotations",
    "جيردير_لارج_يماج_انوتاتيون_ريست_انوتاتيون_انوتاتيون_ريساورك_انسخ_انوتاتيون": "girder_large_image_annotation.rest.annotation.AnnotationResource.copyAnnotation",
    "جيردير_لارج_يماج_انوتاتيون_ريست_انوتاتيون_انوتاتيون_ريساورك_باتش_انوتاتيون": "girder_large_image_annotation.rest.annotation.AnnotationResource.patchAnnotation",
    "جيردير_لارج_يماج_انوتاتيون_ريست_انوتاتيون_انوتاتيون_ريساورك_جد": "girder_large_image_annotation.rest.annotation.AnnotationResource.find",
    "جيردير_لارج_يماج_انوتاتيون_ريست_انوتاتيون_انوتاتيون_ريساورك_جد_انوتاتيد_يماجيس": "girder_large_image_annotation.rest.annotation.AnnotationResource.findAnnotatedImages",
    "جيردير_لارج_يماج_انوتاتيون_ريست_انوتاتيون_انوتاتيون_ريساورك_جلب_انوتاتيون": "girder_large_image_annotation.rest.annotation.AnnotationResource.getAnnotation",
    "جيردير_لارج_يماج_انوتاتيون_ريست_انوتاتيون_انوتاتيون_ريساورك_جلب_انوتاتيون_اكسيس": "girder_large_image_annotation.rest.annotation.AnnotationResource.getAnnotationAccess",
    "جيردير_لارج_يماج_انوتاتيون_ريست_انوتاتيون_انوتاتيون_ريساورك_جلب_انوتاتيون_ستشيما": "girder_large_image_annotation.rest.annotation.AnnotationResource.getAnnotationSchema",
    "جيردير_لارج_يماج_انوتاتيون_ريست_انوتاتيون_انوتاتيون_ريساورك_جلب_انوتاتيون_هيستوري": "girder_large_image_annotation.rest.annotation.AnnotationResource.getAnnotationHistory",
    "جيردير_لارج_يماج_انوتاتيون_ريست_انوتاتيون_انوتاتيون_ريساورك_جلب_انوتاتيون_هيستوري_قائمة": "girder_large_image_annotation.rest.annotation.AnnotationResource.getAnnotationHistoryList",
    "جيردير_لارج_يماج_انوتاتيون_ريست_انوتاتيون_انوتاتيون_ريساورك_جلب_انوتاتيون_ويث_فورمات": "girder_large_image_annotation.rest.annotation.AnnotationResource.getAnnotationWithFormat",
    "جيردير_لارج_يماج_انوتاتيون_ريست_انوتاتيون_انوتاتيون_ريساورك_جلب_عنصر_انوتاتيونس": "girder_large_image_annotation.rest.annotation.AnnotationResource.getItemAnnotations",
    "جيردير_لارج_يماج_انوتاتيون_ريست_انوتاتيون_انوتاتيون_ريساورك_جلب_عنصر_بلوتابل_بيانات": "girder_large_image_annotation.rest.annotation.AnnotationResource.getItemPlottableData",
    "جيردير_لارج_يماج_انوتاتيون_ريست_انوتاتيون_انوتاتيون_ريساورك_جلب_عنصر_بلوتابل_يليمينتس": "girder_large_image_annotation.rest.annotation.AnnotationResource.getItemPlottableElements",
    "جيردير_لارج_يماج_انوتاتيون_ريست_انوتاتيون_انوتاتيون_ريساورك_جلب_عنصر_قائمة_انوتاتيون_كاونتس": "girder_large_image_annotation.rest.annotation.AnnotationResource.getItemListAnnotationCounts",
    "جيردير_لارج_يماج_انوتاتيون_ريست_انوتاتيون_انوتاتيون_ريساورك_جلب_فولدير_انوتاتيونس": "girder_large_image_annotation.rest.annotation.AnnotationResource.getFolderAnnotations",
    "جيردير_لارج_يماج_انوتاتيون_ريست_انوتاتيون_انوتاتيون_ريساورك_جلب_ولد_انوتاتيونس": "girder_large_image_annotation.rest.annotation.AnnotationResource.getOldAnnotations",
    "جيردير_لارج_يماج_انوتاتيون_ريست_انوتاتيون_انوتاتيون_ريساورك_حدّث_انوتاتيون": "girder_large_image_annotation.rest.annotation.AnnotationResource.updateAnnotation",
    "جيردير_لارج_يماج_انوتاتيون_ريست_انوتاتيون_انوتاتيون_ريساورك_حدّث_انوتاتيون_اكسيس": "girder_large_image_annotation.rest.annotation.AnnotationResource.updateAnnotationAccess",
    "جيردير_لارج_يماج_انوتاتيون_ريست_انوتاتيون_انوتاتيون_ريساورك_ريتورن_فولدير_انوتاتيونس": "girder_large_image_annotation.rest.annotation.AnnotationResource.returnFolderAnnotations",
    "جيردير_لارج_يماج_انوتاتيون_ريست_انوتاتيون_انوتاتيون_ريساورك_ريفيرت_انوتاتيون_هيستوري": "girder_large_image_annotation.rest.annotation.AnnotationResource.revertAnnotationHistory",
    "جيردير_لارج_يماج_انوتاتيون_ريست_انوتاتيون_انوتاتيون_ريساورك_ضبط_فولدير_انوتاتيون_اكسيس": "girder_large_image_annotation.rest.annotation.AnnotationResource.setFolderAnnotationAccess",
    "جيردير_لارج_يماج_انوتاتيون_ريست_انوتاتيون_انوتاتيون_ريساورك_ضبط_ميتاداتا": "girder_large_image_annotation.rest.annotation.AnnotationResource.setMetadata",
    "جيردير_لارج_يماج_انوتاتيون_ريست_انوتاتيون_انوتاتيون_ريساورك_كان_إنشاء_فولدير_انوتاتيونس": "girder_large_image_annotation.rest.annotation.AnnotationResource.canCreateFolderAnnotations",
    "جيردير_لارج_يماج_انوتاتيون_ريست_انوتاتيون_انوتاتيون_ريساورك_يكسيست_فولدير_انوتاتيونس": "girder_large_image_annotation.rest.annotation.AnnotationResource.existFolderAnnotations",
    "جيردير_لارج_يماج_انوتاتيون_فاليدات_بولين": "girder_large_image_annotation.validateBoolean",
    "جيردير_لارج_يماج_انوتاتيون_لارج_يماج_انوتاتيون_بلوجين": "girder_large_image_annotation.LargeImageAnnotationPlugin",
    "جيردير_لارج_يماج_انوتاتيون_لارج_يماج_انوتاتيون_بلوجين_حمّل": "girder_large_image_annotation.LargeImageAnnotationPlugin.load",
    "جيردير_لارج_يماج_انوتاتيون_موديلس_انوتاتيون_انوتاتيون": "girder_large_image_annotation.models.annotation.Annotation",
    "جيردير_لارج_يماج_انوتاتيون_موديلس_انوتاتيون_انوتاتيون_إنشاء_انوتاتيون": "girder_large_image_annotation.models.annotation.Annotation.createAnnotation",
    "جيردير_لارج_يماج_انوتاتيون_موديلس_انوتاتيون_انوتاتيون_احذف": "girder_large_image_annotation.models.annotation.Annotation.remove",
    "جيردير_لارج_يماج_انوتاتيون_موديلس_انوتاتيون_انوتاتيون_احذف_ميتاداتا": "girder_large_image_annotation.models.annotation.Annotation.deleteMetadata",
    "جيردير_لارج_يماج_انوتاتيون_موديلس_انوتاتيون_انوتاتيون_احذف_ولد_انوتاتيونس": "girder_large_image_annotation.models.annotation.Annotation.removeOldAnnotations",
    "جيردير_لارج_يماج_انوتاتيون_موديلس_انوتاتيون_انوتاتيون_جد_انوتاتيد_يماجيس": "girder_large_image_annotation.models.annotation.Annotation.findAnnotatedImages",
    "جيردير_لارج_يماج_انوتاتيون_موديلس_انوتاتيون_انوتاتيون_جلب_فيرسيون": "girder_large_image_annotation.models.annotation.Annotation.getVersion",
    "جيردير_لارج_يماج_انوتاتيون_موديلس_انوتاتيون_انوتاتيون_جيوجسون": "girder_large_image_annotation.models.annotation.Annotation.geojson",
    "جيردير_لارج_يماج_انوتاتيون_موديلس_انوتاتيون_انوتاتيون_حدّث_انوتاتيون": "girder_large_image_annotation.models.annotation.Annotation.updateAnnotation",
    "جيردير_لارج_يماج_انوتاتيون_موديلس_انوتاتيون_انوتاتيون_حمّل": "girder_large_image_annotation.models.annotation.Annotation.load",
    "جيردير_لارج_يماج_انوتاتيون_موديلس_انوتاتيون_انوتاتيون_ريفيرت_فيرسيون": "girder_large_image_annotation.models.annotation.Annotation.revertVersion",
    "جيردير_لارج_يماج_انوتاتيون_موديلس_انوتاتيون_انوتاتيون_ساف": "girder_large_image_annotation.models.annotation.Annotation.save",
    "جيردير_لارج_يماج_انوتاتيون_موديلس_انوتاتيون_انوتاتيون_ستشيما": "girder_large_image_annotation.models.annotation.AnnotationSchema",
    "جيردير_لارج_يماج_انوتاتيون_موديلس_انوتاتيون_انوتاتيون_ضبط_اكسيس_قائمة": "girder_large_image_annotation.models.annotation.Annotation.setAccessList",
    "جيردير_لارج_يماج_انوتاتيون_موديلس_انوتاتيون_انوتاتيون_ضبط_ميتاداتا": "girder_large_image_annotation.models.annotation.Annotation.setMetadata",
    "جيردير_لارج_يماج_انوتاتيون_موديلس_انوتاتيون_انوتاتيون_فاليدات": "girder_large_image_annotation.models.annotation.Annotation.validate",
    "جيردير_لارج_يماج_انوتاتيون_موديلس_انوتاتيون_انوتاتيون_فيرسيون_قائمة": "girder_large_image_annotation.models.annotation.Annotation.versionList",
    "جيردير_لارج_يماج_انوتاتيون_موديلس_انوتاتيون_انوتاتيون_ينجيكت_انوتاتيون_جمّع_ضبط": "girder_large_image_annotation.models.annotation.Annotation.injectAnnotationGroupSet",
    "جيردير_لارج_يماج_انوتاتيون_موديلس_انوتاتيون_انوتاتيون_ينيتياليز": "girder_large_image_annotation.models.annotation.Annotation.initialize",
    "جيردير_لارج_يماج_انوتاتيون_موديلس_انوتاتيون_مدّد_ستشيما": "girder_large_image_annotation.models.annotation.extendSchema",
    "جيردير_لارج_يماج_انوتاتيون_موديلس_انوتاتيونيليمينت_انوتاتيونيليمينت": "girder_large_image_annotation.models.annotationelement.Annotationelement",
    "جيردير_لارج_يماج_انوتاتيون_موديلس_انوتاتيونيليمينت_انوتاتيونيليمينت_احذف_ولد_يليمينتس": "girder_large_image_annotation.models.annotationelement.Annotationelement.removeOldElements",
    "جيردير_لارج_يماج_انوتاتيون_موديلس_انوتاتيونيليمينت_انوتاتيونيليمينت_احذف_ويث_كويري": "girder_large_image_annotation.models.annotationelement.Annotationelement.removeWithQuery",
    "جيردير_لارج_يماج_انوتاتيون_موديلس_انوتاتيونيليمينت_انوتاتيونيليمينت_احذف_يليمينتس": "girder_large_image_annotation.models.annotationelement.Annotationelement.removeElements",
    "جيردير_لارج_يماج_انوتاتيون_موديلس_انوتاتيونيليمينت_انوتاتيونيليمينت_جلب_التالي_فيرسيون_قيمة": "girder_large_image_annotation.models.annotationelement.Annotationelement.getNextVersionValue",
    "جيردير_لارج_يماج_انوتاتيون_موديلس_انوتاتيونيليمينت_انوتاتيونيليمينت_جلب_يليمينت_جمّع_ضبط": "girder_large_image_annotation.models.annotationelement.Annotationelement.getElementGroupSet",
    "جيردير_لارج_يماج_انوتاتيون_موديلس_انوتاتيونيليمينت_انوتاتيونيليمينت_جلب_يليمينتس": "girder_large_image_annotation.models.annotationelement.Annotationelement.getElements",
    "جيردير_لارج_يماج_انوتاتيون_موديلس_انوتاتيونيليمينت_انوتاتيونيليمينت_حدّث_يليمينت_مقطع": "girder_large_image_annotation.models.annotationelement.Annotationelement.updateElementChunk",
    "جيردير_لارج_يماج_انوتاتيون_موديلس_انوتاتيونيليمينت_انوتاتيونيليمينت_حدّث_يليمينتس": "girder_large_image_annotation.models.annotationelement.Annotationelement.updateElements",
    "جيردير_لارج_يماج_انوتاتيون_موديلس_انوتاتيونيليمينت_انوتاتيونيليمينت_ساف_يليمينت_اس_ملف": "girder_large_image_annotation.models.annotationelement.Annotationelement.saveElementAsFile",
    "جيردير_لارج_يماج_انوتاتيون_موديلس_انوتاتيونيليمينت_انوتاتيونيليمينت_عدد_يليمينتس": "girder_large_image_annotation.models.annotationelement.Annotationelement.countElements",
    "جيردير_لارج_يماج_انوتاتيون_موديلس_انوتاتيونيليمينت_انوتاتيونيليمينت_يلد_يليمينتس": "girder_large_image_annotation.models.annotationelement.Annotationelement.yieldElements",
    "جيردير_لارج_يماج_انوتاتيون_موديلس_انوتاتيونيليمينت_انوتاتيونيليمينت_ينيتياليز": "girder_large_image_annotation.models.annotationelement.Annotationelement.initialize",
    "جيردير_لارج_يماج_انوتاتيون_ميتاداتا_سيرتش_هاندلير": "girder_large_image_annotation.metadataSearchHandler",
    "جيردير_لارج_يماج_انوتاتيون_هاندليرس_بروسيس_انوتاتيونس": "girder_large_image_annotation.handlers.process_annotations",
    "جيردير_لارج_يماج_انوتاتيون_هاندليرس_ريسولف_انوتاتيون_جيردير_يدس": "girder_large_image_annotation.handlers.resolveAnnotationGirderIds",
    "جيردير_لارج_يماج_انوتاتيون_وتيلس_انوتاتيون_جيو_JSON": "girder_large_image_annotation.utils.AnnotationGeoJSON",
    "جيردير_لارج_يماج_انوتاتيون_وتيلس_انوتاتيون_جيو_JSON_بوليلين_نوع": "girder_large_image_annotation.utils.AnnotationGeoJSON.polylineType",
    "جيردير_لارج_يماج_انوتاتيون_وتيلس_انوتاتيون_جيو_JSON_بوينت_نوع": "girder_large_image_annotation.utils.AnnotationGeoJSON.pointType",
    "جيردير_لارج_يماج_انوتاتيون_وتيلس_انوتاتيون_جيو_JSON_دوّر": "girder_large_image_annotation.utils.AnnotationGeoJSON.rotate",
    "جيردير_لارج_يماج_انوتاتيون_وتيلس_انوتاتيون_جيو_JSON_ريكتانجل_نوع": "girder_large_image_annotation.utils.AnnotationGeoJSON.rectangleType",
    "جيردير_لارج_يماج_انوتاتيون_وتيلس_انوتاتيون_جيو_JSON_سيركل_نوع": "girder_large_image_annotation.utils.AnnotationGeoJSON.circleType",
    "جيردير_لارج_يماج_انوتاتيون_وتيلس_انوتاتيون_جيو_JSON_نص_نوع": "girder_large_image_annotation.utils.AnnotationGeoJSON.textType",
    "جيردير_لارج_يماج_انوتاتيون_وتيلس_انوتاتيون_جيو_JSON_يليبس_نوع": "girder_large_image_annotation.utils.AnnotationGeoJSON.ellipseType",
    "جيردير_لارج_يماج_انوتاتيون_وتيلس_انوتاتيون_جيو_JSON_يليمينت_إلى_جيو_JSON": "girder_large_image_annotation.utils.AnnotationGeoJSON.elementToGeoJSON",
    "جيردير_لارج_يماج_انوتاتيون_وتيلس_بلوتابل_عنصر_بيانات": "girder_large_image_annotation.utils.PlottableItemData",
    "جيردير_لارج_يماج_انوتاتيون_وتيلس_بلوتابل_عنصر_بيانات_بيانات": "girder_large_image_annotation.utils.PlottableItemData.data",
    "جيردير_لارج_يماج_انوتاتيون_وتيلس_بلوتابل_عنصر_بيانات_داتافيل_انوتاتيون_يليمينت_سيليكتور": "girder_large_image_annotation.utils.PlottableItemData.datafileAnnotationElementSelector",
    "جيردير_لارج_يماج_انوتاتيون_وتيلس_بلوتابل_عنصر_بيانات_ريكورد_سيليكتور": "girder_large_image_annotation.utils.PlottableItemData.recordSelector",
    "جيردير_لارج_يماج_انوتاتيون_وتيلس_بلوتابل_عنصر_بيانات_عنصر_اسم_ID_سيليكتور": "girder_large_image_annotation.utils.PlottableItemData.itemNameIDSelector",
    "جيردير_لارج_يماج_انوتاتيون_وتيلس_بلوتابل_عنصر_بيانات_مفتاح_سيليكتور": "girder_large_image_annotation.utils.PlottableItemData.keySelector",
    "جيردير_لارج_يماج_انوتاتيون_وتيلس_جيو_JSON_انوتاتيون": "girder_large_image_annotation.utils.GeoJSONAnnotation",
    "جيردير_لارج_يماج_انوتاتيون_وتيلس_جيو_JSON_انوتاتيون_انوتاتيون_إلى_JSON": "girder_large_image_annotation.utils.GeoJSONAnnotation.annotationToJSON",
    "جيردير_لارج_يماج_انوتاتيون_وتيلس_جيو_JSON_انوتاتيون_بوليجون_نوع": "girder_large_image_annotation.utils.GeoJSONAnnotation.polygonType",
    "جيردير_لارج_يماج_انوتاتيون_وتيلس_جيو_JSON_انوتاتيون_بوليلين_نوع": "girder_large_image_annotation.utils.GeoJSONAnnotation.polylineType",
    "جيردير_لارج_يماج_انوتاتيون_وتيلس_جيو_JSON_انوتاتيون_بوينت_نوع": "girder_large_image_annotation.utils.GeoJSONAnnotation.pointType",
    "جيردير_لارج_يماج_انوتاتيون_وتيلس_جيو_JSON_انوتاتيون_ريكتانجل_نوع": "girder_large_image_annotation.utils.GeoJSONAnnotation.rectangleType",
    "جيردير_لارج_يماج_انوتاتيون_وتيلس_جيو_JSON_انوتاتيون_سيركل_نوع": "girder_large_image_annotation.utils.GeoJSONAnnotation.circleType",
    "جيردير_لارج_يماج_انوتاتيون_وتيلس_جيو_JSON_انوتاتيون_لينيسترينج_نوع": "girder_large_image_annotation.utils.GeoJSONAnnotation.linestringType",
    "جيردير_لارج_يماج_انوتاتيون_وتيلس_جيو_JSON_انوتاتيون_مولتيبوليجون_نوع": "girder_large_image_annotation.utils.GeoJSONAnnotation.multipolygonType",
    "جيردير_لارج_يماج_انوتاتيون_وتيلس_جيو_JSON_انوتاتيون_مولتيبوينت_نوع": "girder_large_image_annotation.utils.GeoJSONAnnotation.multipointType",
    "جيردير_لارج_يماج_انوتاتيون_وتيلس_جيو_JSON_انوتاتيون_مولتيلينيسترينج_نوع": "girder_large_image_annotation.utils.GeoJSONAnnotation.multilinestringType",
    "جيردير_لارج_يماج_انوتاتيون_وتيلس_جيو_JSON_انوتاتيون_نص_نوع": "girder_large_image_annotation.utils.GeoJSONAnnotation.textType",
    "جيردير_لارج_يماج_انوتاتيون_وتيلس_جيو_JSON_انوتاتيون_يليبس_نوع": "girder_large_image_annotation.utils.GeoJSONAnnotation.ellipseType",
    "جيردير_لارج_يماج_انوتاتيون_وتيلس_هل_جيو_JSON": "girder_large_image_annotation.utils.isGeoJSON",
}

GIRDER_LARGE_IMAGE_ANNOTATION_CONSTS = {
    "جيردير_لارج_يماج_انوتاتيون_كونستانتس_انوتاتيون_اكسيس_FLAG": "girder_large_image_annotation.constants.ANNOTATION_ACCESS_FLAG",
    "جيردير_لارج_يماج_انوتاتيون_لارج_يماج_انوتاتيون_بلوجين_ديسبلي_NAME": "girder_large_image_annotation.LargeImageAnnotationPlugin.DISPLAY_NAME",
    "جيردير_لارج_يماج_انوتاتيون_لارج_يماج_انوتاتيون_بلوجين_كلينت_ساورك_PATH": "girder_large_image_annotation.LargeImageAnnotationPlugin.CLIENT_SOURCE_PATH",
    "جيردير_لارج_يماج_انوتاتيون_موديلس_انوتاتيون_فاليدات_ARRAY_طول": "girder_large_image_annotation.models.annotation.VALIDATE_ARRAY_LENGTH",
    "جيردير_لارج_يماج_انوتاتيون_موديلس_انوتاتيونيليمينت_MAX_يليمينت_CHECK": "girder_large_image_annotation.models.annotationelement.MAX_ELEMENT_CHECK",
    "جيردير_لارج_يماج_انوتاتيون_موديلس_انوتاتيونيليمينت_MAX_يليمينت_USER_دوكومينت": "girder_large_image_annotation.models.annotationelement.MAX_ELEMENT_USER_DOCUMENT",
    "جيردير_لارج_يماج_انوتاتيون_موديلس_انوتاتيونيليمينت_MAX_يليمينت_دوكومينت": "girder_large_image_annotation.models.annotationelement.MAX_ELEMENT_DOCUMENT",
}

IMPORT_MODULES = ['girder_large_image_annotation', 'girder_large_image_annotation.constants', 'girder_large_image_annotation.handlers', 'girder_large_image_annotation.models.annotation', 'girder_large_image_annotation.models.annotationelement', 'girder_large_image_annotation.rest.annotation', 'girder_large_image_annotation.utils']
IMPORT_CHECK = r"(?<![\w.])(?:girder_large_image_annotation)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

GIRDER_LARGE_IMAGE_ANNOTATION_HELP = [
    "# girder_large_image_annotation - مكتبة girder_large_image_annotation للغة APL",
]

_GIRDER_LARGE_IMAGE_ANNOTATION_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _girder_large_image_annotation_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in GIRDER_LARGE_IMAGE_ANNOTATION_CONSTS:
        return GIRDER_LARGE_IMAGE_ANNOTATION_CONSTS[word]
    if word in GIRDER_LARGE_IMAGE_ANNOTATION_FUNCS:
        return GIRDER_LARGE_IMAGE_ANNOTATION_FUNCS[word] + (open_paren or "")
    return match.group(0)


def GIRDER_LARGE_IMAGE_ANNOTATION_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _GIRDER_LARGE_IMAGE_ANNOTATION_TOKEN.sub(_girder_large_image_annotation_replace, text)
