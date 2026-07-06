import axios from "axios";

const api = axios.create({

    baseURL: "http://localhost:8000"

});

export const saveDraft = (pageKey, content) => {

    return api.put(

        `/cms/pages/${pageKey}/draft`,

        {

            content

        }

    );

};

export default api;