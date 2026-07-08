from rest_framework.views import exception_handler
from rest_framework import status
from rest_framework.response import Response


def custom_exception_handler(exc, context):
    response = exception_handler(exc, context)

    # If DRF handled the exception
    if response is not None:

        customized_response = {
            "success": False,
            "message": "Request failed",
            "data": None,
            "errors": response.data,
            "meta": None,
        }

        response.data = customized_response
        return response

    # Let Django handle unexpected errors (DO NOT override fully)
    return None


# def custom_exception_handler(exc, context):

#     response = exception_handler(exc, context)

#     if response is not None:

#         customized_response = {
#             "success": False,
#             "message": "Request failed",
#             "data": None,
#             "errors": response.data,
#             "meta": None,
#         }

#         response.data = customized_response

#         return response

#     return Response(
#         {
#             "success": False,
#             "message": "Internal server error",
#             "data": None,
#             "errors": {"detail": ["Something unexpected happened"]},
#             "meta": None,
#         },
#         status=status.HTTP_500_INTERNAL_SERVER_ERROR,
#     )
