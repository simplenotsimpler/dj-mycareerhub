const toggleCurrentReference = () => {
  const isDeceasedCheckbox = document.querySelector("#id_is_deceased");
  const isCurrentReferenceCheckbox = document.querySelector(
    "#id_current_reference"
  );
  const currentReferenceFieldBox = document.querySelector(
    ".field-current_reference.fieldBox"
  );

  const disableCurrentReference = () => {
    isCurrentReferenceCheckbox.checked = false;
    isCurrentReferenceCheckbox.disabled = true;
    currentReferenceFieldBox?.classList.add("is-disabled");    
  };

  const enableCurrentReference = () => {
    isCurrentReferenceCheckbox.disabled = false;
    currentReferenceFieldBox?.classList.remove("is-disabled");    
  };

  const updateReferenceState = () => {
    isDeceasedCheckbox.checked
      ? disableCurrentReference()
      : enableCurrentReference();
  };

  if (isDeceasedCheckbox) {
    updateReferenceState();
    isDeceasedCheckbox.addEventListener("change", updateReferenceState);
  }
};

document.addEventListener("DOMContentLoaded", () => {
  toggleCurrentReference();
});
