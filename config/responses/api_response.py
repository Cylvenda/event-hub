from rest_framework.response import Response


class ApiResponse:

    @staticmethod
    def success(
        message="Success",
        data=None,
        meta=None,
        status_code=200,
    ):

        response = {
            "success": True,
            "message": message,
            "data": data,
            "errors": None,
            "meta": meta,
        }

        return Response(response, status=status_code)

    @staticmethod
    def error(
        message="Something went wrong",
        errors=None,
        meta=None,
        status_code=400,
    ):

        response = {
            "success": False,
            "message": message,
            "data": None,
            "errors": errors,
            "meta": meta,
        }

        return Response(response, status=status_code)
