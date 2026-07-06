import { useEffect, useState } from "react";

import api from "../api/cmsApi";

export default function useEditor(pageKey){

    const [loading,setLoading]=useState(true);

    const [page,setPage]=useState(null);

    useEffect(()=>{

        api.get(`/cms/pages/${pageKey}/editor`)

        .then((res)=>{

            setPage(res.data);

            setLoading(false);

        });

    },[pageKey]);

    return {

        page,

        loading

    }

}