
import { useFormik } from "formik";
import * as yup from "yup";

export function YupDemo() {

    const formik = useFormik({
        initialValues: {
            UserName: '',
            Age: '',
            Mobile: ''
        },

        validationSchema: yup.object({
            UserName: yup.string()
                .required('UserName Required')
                .min(4, 'Name too Short'),

            Age: yup.number()
                .required('Age Required')
                .min(18, 'Age must be at least 18'),

            Mobile: yup.string()
                .required('Mobile Required')
                .matches(/^\+91\d{10}$/, 'Invalid Mobile +91 10 Digits')
        }),

        onSubmit: (data) => {
            console.log(data);
        }
    });

    return (
        <div className="container-fluid">
            <form onSubmit={formik.handleSubmit} noValidate>

                <dl>
                    <dt>Name</dt>
                    <dd>
                        <input
                            type="text"
                            name="UserName"
                            value={formik.values.UserName}
                            onChange={formik.handleChange}
                            onBlur={formik.handleBlur}
                        />
                    </dd>

                    <dd className="text-danger">
                        {formik.touched.UserName && formik.errors.UserName}
                    </dd>

                    <dt>Age</dt>
                    <dd>
                        <input
                            type="number"
                            name="Age"
                            value={formik.values.Age}
                            onChange={formik.handleChange}
                            onBlur={formik.handleBlur}
                        />
                    </dd>

                    <dd className="text-danger">
                        {formik.touched.Age && formik.errors.Age}
                    </dd>

                    <dt>Mobile</dt>
                    <dd>
                        <input
                            type="text"
                            name="Mobile"
                            value={formik.values.Mobile}
                            onChange={formik.handleChange}
                            onBlur={formik.handleBlur}
                        />
                    </dd>

                    <dd className="text-danger">
                        {formik.touched.Mobile && formik.errors.Mobile}
                    </dd>
                </dl>

                <button type="submit">Register</button>

            </form>
        </div>
    );
}
