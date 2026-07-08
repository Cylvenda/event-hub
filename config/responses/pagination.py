from rest_framework.pagination import PageNumberPagination
from rest_framework.response import Response


class StandardResultsPagination(PageNumberPagination):

    page_size = 15
    page_size_query_param = "page_size"
    max_page_size = 100

    def get_paginated_response(self, data):

        return Response(
            {
                "success": True,
                "message": "Data fetched successfully",
                "data": data,
                "errors": None,
                "meta": {
                    "pagination": {
                        "page": self.page.number,
                        "page_size": self.page.paginator.per_page,
                        "total_pages": self.page.paginator.num_pages,
                        "total_items": self.page.paginator.count,
                        "has_next": self.page.has_next(),
                        "has_previous": self.page.has_previous(),
                    }
                },
            }
        )
