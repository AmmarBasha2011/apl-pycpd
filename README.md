Last updated: 2026-12-07

# مكتبة pycpd للغة APL

مكتبة pycpd للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `pycpd`.

## التثبيت

```
عمار مكتبة تحميل pycpd
```

أو من داخل مشروعك:

```apl
استورد pycpd
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `pycpd`، فلازم تكون متسطبة:

```
pip install pycpd
```

## الكلمات اللي بتضيفها

**27 عنصراً عربياً** (الدوال: 27، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `بيكبد_افين_ريجيستراتيون_افين_ريجيستراتيون` | `pycpd.affine_registration.AffineRegistration` | دالة |
| `بيكبد_افين_ريجيستراتيون_افين_ريجيستراتيون_ترانسفورم_بوينت_كلاود` | `pycpd.affine_registration.AffineRegistration.transform_point_cloud` | دالة |
| `بيكبد_افين_ريجيستراتيون_افين_ريجيستراتيون_جلب_ريجيستراتيون_باراميتيرس` | `pycpd.affine_registration.AffineRegistration.get_registration_parameters` | دالة |
| `بيكبد_افين_ريجيستراتيون_افين_ريجيستراتيون_حدّث_ترانسفورم` | `pycpd.affine_registration.AffineRegistration.update_transform` | دالة |
| `بيكبد_افين_ريجيستراتيون_افين_ريجيستراتيون_حدّث_فاريانك` | `pycpd.affine_registration.AffineRegistration.update_variance` | دالة |
| `بيكبد_ديفورمابل_ريجيستراتيون_جاوسيان_كيرنيل` | `pycpd.deformable_registration.gaussian_kernel` | دالة |
| `بيكبد_ديفورمابل_ريجيستراتيون_ديفورمابل_ريجيستراتيون` | `pycpd.deformable_registration.DeformableRegistration` | دالة |
| `بيكبد_ديفورمابل_ريجيستراتيون_ديفورمابل_ريجيستراتيون_ترانسفورم_بوينت_كلاود` | `pycpd.deformable_registration.DeformableRegistration.transform_point_cloud` | دالة |
| `بيكبد_ديفورمابل_ريجيستراتيون_ديفورمابل_ريجيستراتيون_جلب_ريجيستراتيون_باراميتيرس` | `pycpd.deformable_registration.DeformableRegistration.get_registration_parameters` | دالة |
| `بيكبد_ديفورمابل_ريجيستراتيون_ديفورمابل_ريجيستراتيون_حدّث_ترانسفورم` | `pycpd.deformable_registration.DeformableRegistration.update_transform` | دالة |
| `بيكبد_ديفورمابل_ريجيستراتيون_ديفورمابل_ريجيستراتيون_حدّث_فاريانك` | `pycpd.deformable_registration.DeformableRegistration.update_variance` | دالة |
| `بيكبد_ريجيد_ريجيستراتيون_ريجيد_ريجيستراتيون` | `pycpd.rigid_registration.RigidRegistration` | دالة |
| `بيكبد_ريجيد_ريجيستراتيون_ريجيد_ريجيستراتيون_ترانسفورم_بوينت_كلاود` | `pycpd.rigid_registration.RigidRegistration.transform_point_cloud` | دالة |
| `بيكبد_ريجيد_ريجيستراتيون_ريجيد_ريجيستراتيون_جلب_ريجيستراتيون_باراميتيرس` | `pycpd.rigid_registration.RigidRegistration.get_registration_parameters` | دالة |
| `بيكبد_ريجيد_ريجيستراتيون_ريجيد_ريجيستراتيون_حدّث_ترانسفورم` | `pycpd.rigid_registration.RigidRegistration.update_transform` | دالة |
| `بيكبد_ريجيد_ريجيستراتيون_ريجيد_ريجيستراتيون_حدّث_فاريانك` | `pycpd.rigid_registration.RigidRegistration.update_variance` | دالة |
| `بيكبد_وتيليتي_هل_بوسيتيف_سيمي_ديفينيت` | `pycpd.utility.is_positive_semi_definite` | دالة |
| `بيكبد_يمريجيستراتيون_EM_ريجيستراتيون` | `pycpd.emregistration.EMRegistration` | دالة |
| `بيكبد_يمريجيستراتيون_EM_ريجيستراتيون_ترانسفورم_بوينت_كلاود` | `pycpd.emregistration.EMRegistration.transform_point_cloud` | دالة |
| `بيكبد_يمريجيستراتيون_EM_ريجيستراتيون_جلب_ريجيستراتيون_باراميتيرس` | `pycpd.emregistration.EMRegistration.get_registration_parameters` | دالة |
| `بيكبد_يمريجيستراتيون_EM_ريجيستراتيون_حدّث_ترانسفورم` | `pycpd.emregistration.EMRegistration.update_transform` | دالة |
| `بيكبد_يمريجيستراتيون_EM_ريجيستراتيون_حدّث_فاريانك` | `pycpd.emregistration.EMRegistration.update_variance` | دالة |
| `بيكبد_يمريجيستراتيون_EM_ريجيستراتيون_ريجيستير` | `pycpd.emregistration.EMRegistration.register` | دالة |
| `بيكبد_يمريجيستراتيون_EM_ريجيستراتيون_كرر` | `pycpd.emregistration.EMRegistration.iterate` | دالة |
| `بيكبد_يمريجيستراتيون_EM_ريجيستراتيون_ماكسيميزاتيون` | `pycpd.emregistration.EMRegistration.maximization` | دالة |
| `بيكبد_يمريجيستراتيون_EM_ريجيستراتيون_يكسبيكتاتيون` | `pycpd.emregistration.EMRegistration.expectation` | دالة |
| `بيكبد_يمريجيستراتيون_ينيتياليز_سيجما_2` | `pycpd.emregistration.initialize_sigma2` | دالة |
