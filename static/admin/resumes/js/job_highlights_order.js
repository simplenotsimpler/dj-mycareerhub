// Preserve Django's original sorting for other admin fields.
const djangoSelectBoxSort = SelectBox.sort;

// Retain the server-rendered ordering for job highlights.
const jobHighlightSelectBoxSort = function (id) {
    if (
        id === "id_job_highlights_from" ||
        id === "id_job_highlights_to"
    ) {
        return;
    }

    djangoSelectBoxSort.call(this, id);
};

SelectBox.sort = jobHighlightSelectBoxSort;